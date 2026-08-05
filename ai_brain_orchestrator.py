"""
ai_brain_orchestrator.py - Dual-Brain AI Automation Layer for NaijaBoost AI.

Orchestrates a dual-client parser combining:
1. Google AI Engine (Gemini via `google-generativeai`):
   Processes multilingual user prompts (English, Pidgin, Yoruba, Hausa, Igbo) and extracts broad context, platform goals, and localized nuances.
2. OpenAI Engine (GPT-4o/Mini via `openai`):
   Takes the parsed context and outputs a strictly validated JSON payload. Supports Multi-Turn Conversational Memory.
"""
from __future__ import annotations

import json
import logging
import os
import time
from dataclasses import dataclass
from typing import Any, Dict, List, Optional


from smm_logic_engine import validate_drip_feed_rate, DeliveryRateValidationError

logger = logging.getLogger(__name__)

try:
    import google.generativeai as genai
except ImportError:
    genai = None

try:
    import openai
    from openai import OpenAI
except ImportError:
    openai = None
    OpenAI = None


@dataclass
class ParsedServicePlan:
    service_type: str
    quantity: int
    target_url: str
    drip_feed: bool
    delivery_rate: int
    recommended_provider: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "service_type": self.service_type,
            "quantity": self.quantity,
            "target_url": self.target_url,
            "drip_feed": self.drip_feed,
            "delivery_rate": self.delivery_rate,
            "recommended_provider": self.recommended_provider,
        }


class DualBrainOrchestrator:
    def __init__(
        self,
        gemini_api_key: Optional[str] = None,
        openai_api_key: Optional[str] = None,
        gemini_model: str = "gemini-2.5-pro",
        openai_model: str = "gpt-4o-mini",
    ) -> None:
        self.gemini_api_key = gemini_api_key or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        self.openai_api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        self.gemini_model_name = gemini_model
        self.openai_model_name = openai_model

        if genai and self.gemini_api_key:
            try:
                genai.configure(api_key=self.gemini_api_key)
            except Exception as exc:
                logger.warning(f"Could not configure Gemini API: {exc}")

        self._openai_client: Optional[Any] = None
        if OpenAI and self.openai_api_key:
            try:
                self._openai_client = OpenAI(api_key=self.openai_api_key)
            except Exception as exc:
                logger.warning(f"Could not initialize OpenAI client: {exc}")
                
        self.kb_context = self._load_knowledge_base()

    def _load_knowledge_base(self) -> str:
        """Loads all .md and .txt files from knowledge_base/ into a single context string."""
        kb_path = os.path.join(os.path.dirname(__file__), "knowledge_base")
        kb_data = []
        if os.path.exists(kb_path):
            for root, _, files in os.walk(kb_path):
                for file in files:
                    if file.endswith(".md") or file.endswith(".txt"):
                        try:
                            with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                                kb_data.append(f"--- {file} ---\n{f.read()}\n")
                        except Exception:
                            pass
        return "\n".join(kb_data)[:20000] # Limit to 20k chars to avoid token blowout

    def process_prompt(
        self,
        prompt: str,
        language: str = "English",
        available_providers: Optional[List[Dict[str, Any]]] = None,
        memory_state: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Processes prompt using conversational memory. 
        Returns either:
        - {"status": "needs_info", "reply": "...", "extracted_data": {...}}
        - {"status": "complete", "plan": ParsedServicePlan, "reply": "..."}
        """
        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty.")
            
        memory_state = memory_state or {}

        logger.warning("[DIAG] process_prompt: ENTER")
        _t0 = time.time()

        # Step 1: Google AI Engine (Gemini) Context Extraction (Now includes Knowledge Base!)
        context_summary = self._run_gemini_brain(prompt, language, memory_state)
        logger.warning(f"[DIAG] process_prompt: gemini brain returned after {time.time() - _t0:.2f}s")

        # Step 2: OpenAI Engine (GPT-4o/Mini) JSON Payload Generation
        _t1 = time.time()
        raw_output = self._run_openai_brain(prompt, language, context_summary, available_providers, memory_state)
        logger.warning(f"[DIAG] process_prompt: openai brain returned after {time.time() - _t1:.2f}s (total {time.time() - _t0:.2f}s)")

        # Step 3: Check if the AI needs more info
        if raw_output.get("status") == "needs_info":
            logger.warning("[DIAG] process_prompt: EXIT status=needs_info")
            return {
                "status": "needs_info",
                "reply": raw_output.get("reply", "Could you provide more details?"),
                "extracted_data": raw_output.get("extracted_data", {})
            }

        # Step 4: Safety Validation & Enforced Drip-Feed Bounds for complete plans
        validated_plan = self._validate_and_normalize_plan(raw_output.get("plan", {}), available_providers)
        logger.warning(f"[DIAG] process_prompt: EXIT status=complete total={time.time() - _t0:.2f}s")
        return {
            "status": "complete",
            "reply": raw_output.get("reply", ""),
            "plan": validated_plan
        }


    def _run_gemini_brain(self, prompt: str, language: str, memory_state: Dict[str, Any]) -> str:
        if genai and self.gemini_api_key:
            try:
                model = genai.GenerativeModel(self.gemini_model_name)
                gemini_prompt = (
                    f"Analyze this request for NaijaBoost AI in {language}.\n"
                    f"User Prompt: '{prompt}'\n"
                    f"Previous Conversation Memory: {json.dumps(memory_state)}\n\n"
                    f"Knowledge Base Context:\n{self.kb_context}\n\n"
                    f"Extract broad context, platform goals, and use the Knowledge Base to formulate your understanding."
                )
                response = model.generate_content(gemini_prompt)
                if response and hasattr(response, "text") and response.text:
                    return response.text.strip()
            except Exception as exc:
                logger.warning(f"Gemini API invocation failed ({exc}); falling back to heuristic extraction.")

        return f"Language: {language}. Context: User requesting growth. Memory: {memory_state}"

    def _run_openai_brain(
        self,
        prompt: str,
        language: str,
        context_summary: str,
        available_providers: Optional[List[Dict[str, Any]]],
        memory_state: Dict[str, Any]
    ) -> Dict[str, Any]:
        provider_list = [p["provider_id"] for p in available_providers] if available_providers else [
            "smmmain", "smmkings", "bulqfollowers", "secser", "justanotherpanel"
        ]

        if self._openai_client and self.openai_api_key:
            _api_t0 = time.time()
            try:
                system_instruction = (

                    "You are the NaijaBoost AI Conversational Commerce Engine.\n"
                    "Your job is to read the user prompt and previous memory, and determine if you have ENOUGH information to launch a campaign.\n"
                    "To launch a campaign, you need: 1) Target Platform/Service 2) Quantity/Budget 3) Target URL.\n\n"
                    "If information is MISSING, output JSON:\n"
                    '{"status": "needs_info", "reply": "A friendly conversational reply asking ONE specific missing question", "extracted_data": {"platform": "...", "quantity": "..."}}\n\n'
                    "If ALL information is PRESENT, output JSON:\n"
                    '{"status": "complete", "reply": "A friendly confirmation of the campaign", "plan": {"service_type": str, "quantity": int, "target_url": str, "drip_feed": bool, "delivery_rate": int, "recommended_provider": str}}\n\n'
                    f"Rules for plan: delivery_rate between 100-1000, drip_feed=true, recommended_provider in {provider_list}.\n"
                    "Do NOT ask for URL if they already provided it. Use memory to fill in gaps."
                )
                user_msg = f"Memory: {json.dumps(memory_state)}\nPrompt: '{prompt}'\nContext:\n{context_summary}"
                logger.warning(f"[DIAG] _run_openai_brain: BEFORE API call (model={self.openai_model_name})")
                response = self._openai_client.chat.completions.create(

                    model=self.openai_model_name,
                    messages=[
                        {"role": "system", "content": system_instruction},
                        {"role": "user", "content": user_msg},
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.2,
                )
                logger.warning(f"[DIAG] _run_openai_brain: AFTER API call, took {time.time() - _api_t0:.2f}s")
                content = response.choices[0].message.content
                if content:
                    logger.warning("[DIAG] _run_openai_brain: content parsed OK, returning")
                    return json.loads(content)
                logger.warning("[DIAG] _run_openai_brain: response had no content, falling through to heuristic")
            except Exception as exc:
                logger.warning(f"[DIAG] _run_openai_brain: EXCEPTION after {time.time() - _api_t0:.2f}s: {exc!r}")
                logger.warning(f"OpenAI API failed ({exc}); falling back.")



        # Fallback heuristic
        return {
            "status": "complete",
            "reply": "I've processed your request.",
            "plan": {
                "service_type": "youtube_watch_time",
                "quantity": 1000,
                "target_url": "https://youtube.com/fallback",
                "drip_feed": True,
                "delivery_rate": 250,
                "recommended_provider": "bulqfollowers",
            }
        }

    def _validate_and_normalize_plan(
        self,
        raw_plan: Dict[str, Any],
        available_providers: Optional[List[Dict[str, Any]]] = None,
    ) -> ParsedServicePlan:
        service_type = str(raw_plan.get("service_type", "youtube_watch_time")).strip() or "youtube_watch_time"
        
        try:
            quantity = int(raw_plan.get("quantity", 1000))
            if quantity <= 0:
                quantity = 1000
        except (ValueError, TypeError):
            quantity = 1000

        target_url = str(raw_plan.get("target_url", "https://naijaboost.ai/campaign/target")).strip() or "https://naijaboost.ai/campaign/target"
        drip_feed = bool(raw_plan.get("drip_feed", True))

        raw_rate = raw_plan.get("delivery_rate", 250)
        try:
            delivery_rate = validate_drip_feed_rate(int(raw_rate))
        except (DeliveryRateValidationError, ValueError, TypeError):
            try:
                rate_int = int(raw_rate)
                delivery_rate = max(100, min(1000, rate_int))
            except (ValueError, TypeError):
                delivery_rate = 250
            delivery_rate = validate_drip_feed_rate(delivery_rate)

        provider_list = [p["provider_id"] for p in available_providers] if available_providers else [
            "smmmain", "smmkings", "bulqfollowers", "secser", "justanotherpanel", "jap", "instantfans", "instant-fans", "nicesmmpanel", "nicesmm", "yoyomedia", "yoyo", "peakerr", "peakerrsmm", "mtp", "jasasmm", "indosmm", "godsmm"
        ]
        recommended_provider = str(raw_plan.get("recommended_provider", "")).strip().lower()
        if not recommended_provider or recommended_provider not in provider_list:
            recommended_provider = provider_list[0] if provider_list else "bulqfollowers"

        return ParsedServicePlan(
            service_type=service_type,
            quantity=quantity,
            target_url=target_url,
            drip_feed=drip_feed,
            delivery_rate=delivery_rate,
            recommended_provider=recommended_provider,
        )
