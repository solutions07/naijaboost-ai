"""
conversation_manager.py - Multi-Turn AI Conversation Manager (Phase 4A)

Provides ChatGPT-style natural, incremental information gathering for
campaign creation. Sits ON TOP OF the existing production AI stack:

    - ai_brain_orchestrator.DualBrainOrchestrator  (final plan generation,
      safety validation, provider-aware normalization)
    - provider routing / wallet engine              (handled by main.py,
      untouched by this module)

This module does NOT duplicate the orchestrator's responsibilities. It
adds a deterministic, cheap "slot-filling" layer that:

    1. Tracks per-user conversation state across multiple HTTP requests.
    2. Detects which required pieces of information are still missing.
    3. Asks exactly ONE next question at a time (with quick-reply choices
       where relevant), instead of an all-at-once form.
    4. Allows a user to leave mid-conversation and resume later without
       losing progress.
    5. Once every required slot is filled, hands off a synthesized prompt
       to the existing DualBrainOrchestrator for final plan generation.
"""
from __future__ import annotations

import re
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from url_validator import extract_url as validator_extract_url, validate_url
from wallet_readiness_advisor import WalletReadinessAdvisor



# ---------------------------------------------------------------------------
# Slot definitions
# ---------------------------------------------------------------------------

PLATFORM_KEYWORDS: Dict[str, List[str]] = {
    "music_streaming": [
        "spotify", "audiomack", "boomplay", "apple music", "music streaming",
        "stream", "song", "track", "playlist",
    ],
    "social_followers": [
        "instagram", "tiktok", "twitter", "x.com", "facebook", "followers",
        "social media", "likes", "ig", "fb",
    ],
    "youtube_watch_time": [
        "youtube", "watch time", "video views", "yt",
    ],
    "bulk_growth": [
        "bulk", "growth package", "everything", "all platforms",
    ],
}

GOAL_OPTIONS: Dict[str, List[str]] = {
    "music_streaming": ["Streams", "Followers", "Playlist Adds", "Monthly Listeners"],
    "social_followers": ["Followers", "Likes", "Views", "Comments"],
    "youtube_watch_time": ["Watch Time", "Views", "Subscribers"],
    "bulk_growth": ["Followers", "Engagement", "Views"],
}

URL_PATTERN = re.compile(r"https?://[^\s]+", re.IGNORECASE)
QUANTITY_PATTERN = re.compile(r"\b(\d{2,7})\b")

REQUIRED_SLOTS = ["platform", "goal", "quantity", "target_url"]

DEFAULT_SESSION_TTL_SECONDS = 1800  # 30 minutes of inactivity before a fresh start


@dataclass
class ConversationState:
    """Per-user multi-turn conversation memory. One instance per active user."""

    user_id: str
    slots: Dict[str, Any] = field(default_factory=dict)
    stage: str = "awaiting_platform"
    history: List[Dict[str, str]] = field(default_factory=list)
    last_question: Optional[str] = None
    created_at: float = field(default_factory=time.time)
    updated_at: float = field(default_factory=time.time)

    def touch(self) -> None:
        self.updated_at = time.time()

    def is_stale(self, ttl_seconds: int = DEFAULT_SESSION_TTL_SECONDS) -> bool:
        return (time.time() - self.updated_at) > ttl_seconds

    def missing_slots(self) -> List[str]:
        return [slot for slot in REQUIRED_SLOTS if not self.slots.get(slot)]

    def is_complete(self) -> bool:
        return not self.missing_slots()


class ConversationManager:
    """
    Deterministic multi-turn slot-filling layer wrapping the existing
    DualBrainOrchestrator. Session storage is in-memory per-process,
    mirroring the pre-existing `ACTIVE_SESSIONS` pattern in main.py, so it
    can be swapped for a persistent store (Redis/DB) in a later phase
    without changing this class's public interface.
    """

    def __init__(self, orchestrator: Any, wallet_engine: Any = None) -> None:
        self.orchestrator = orchestrator
        self._sessions: Dict[str, ConversationState] = {}
        # Phase 5B: wallet_engine is optional so existing callers/tests that
        # construct ConversationManager(orchestrator) keep working unchanged.
        # When provided, wallet readiness advisories are attached to
        # needs_info responses once platform+goal+quantity are known.
        self.wallet_advisor = WalletReadinessAdvisor(wallet_engine) if wallet_engine is not None else None


    # ------------------------------------------------------------------
    # Session lifecycle / context persistence
    # ------------------------------------------------------------------

    def get_or_create_session(self, user_id: str) -> ConversationState:
        session = self._sessions.get(user_id)
        if session is None or session.is_stale():
            session = ConversationState(user_id=user_id)
            self._sessions[user_id] = session
        return session

    def reset_session(self, user_id: str) -> None:
        self._sessions.pop(user_id, None)

    def complete_session(self, user_id: str) -> None:
        """Called by the route AFTER a campaign has actually been created
        successfully (e.g. after wallet balance is confirmed), so an
        insufficient-funds response does not wipe the user's progress."""
        self.reset_session(user_id)

    def get_session_snapshot(self, user_id: str) -> Optional[Dict[str, Any]]:
        session = self._sessions.get(user_id)
        if not session:
            return None
        return {
            "stage": session.stage,
            "slots": dict(session.slots),
            "last_question": session.last_question,
            "turns": len(session.history),
        }

    # ------------------------------------------------------------------
    # Deterministic extraction helpers (cheap, run before any LLM call)
    # ------------------------------------------------------------------

    @staticmethod
    def _extract_platform(text: str) -> Optional[str]:
        lower = text.lower()
        for category, keywords in PLATFORM_KEYWORDS.items():
            if any(kw in lower for kw in keywords):
                return category
        return None

    @staticmethod
    def _extract_quantity(text: str) -> Optional[int]:
        match = QUANTITY_PATTERN.search(text.replace(",", ""))
        if match:
            try:
                value = int(match.group(1))
                if value > 0:
                    return value
            except ValueError:
                pass
        return None

    @staticmethod
    def _extract_url(text: str) -> Optional[str]:
        """Phase 5A integration: reuse url_validator's extraction/validation
        instead of re-implementing URL parsing here."""
        return validator_extract_url(text)


    @staticmethod
    def _extract_goal(text: str, options: List[str]) -> Optional[str]:
        lower = text.lower()
        for opt in options:
            if opt.lower() in lower:
                return opt
        return None

    # ------------------------------------------------------------------
    # Question sequencing / smart reply generation
    # ------------------------------------------------------------------

    def _next_question(self, session: ConversationState) -> Dict[str, Any]:
        """Determines the SINGLE next question to ask, with quick-reply
        choices where relevant, based on the first missing required slot."""
        missing = session.missing_slots()
        next_slot = missing[0]

        if next_slot == "platform":
            session.stage = "awaiting_platform"
            question = (
                "Great! What would you like to grow — Spotify, Instagram, "
                "TikTok, YouTube, or something else?"
            )
            choices: List[str] = []
        elif next_slot == "goal":
            session.stage = "awaiting_goal"
            platform = session.slots.get("platform", "social_followers")
            choices = GOAL_OPTIONS.get(platform, ["Followers", "Engagement", "Views"])
            question = "What would you like to grow?"
        elif next_slot == "quantity":
            session.stage = "awaiting_quantity"
            question = "How many would you like?"
            choices = []
        else:  # target_url
            session.stage = "awaiting_url"
            question = "Please paste your link (Spotify/Instagram/TikTok/YouTube URL)."
            choices = []

        session.last_question = question
        return {"reply": question, "choices": choices, "stage": session.stage}

    @staticmethod
    def _collected_summary(session: ConversationState) -> str:
        """Phase 4B: builds a human-readable summary of what has already
        been collected, e.g. 'We already selected Spotify Streams.' Used
        for resume messaging so the user is never re-asked for info they
        already gave."""
        parts = []
        platform = session.slots.get("platform")
        goal = session.slots.get("goal")
        if platform and goal:
            platform_label = platform.replace("_", " ").title()
            parts.append(f"We already selected {platform_label} {goal}.")
        elif platform:
            parts.append(f"We already selected {platform.replace('_', ' ').title()}.")
        if session.slots.get("quantity"):
            parts.append(f"Quantity: {session.slots['quantity']}.")
        if session.slots.get("target_url"):
            parts.append("Your link is saved.")
        return " ".join(parts)


    # ------------------------------------------------------------------
    # Main entry point
    # ------------------------------------------------------------------

    def handle_message(
        self,
        user_id: str,
        message: str,
        language: str = "English",
        available_providers: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """
        Processes a single conversational turn for `user_id`.

        Returns one of:
          {"status": "needs_info", "reply": str, "choices": [...], "data": {...}}
          {"status": "complete", "reply": str, "plan": ParsedServicePlan, "data": {...}}
        """
        if not message or not message.strip():
            raise ValueError("Message cannot be empty.")

        session = self.get_or_create_session(user_id)

        # A "resume" is when the user already has partial progress from a
        # previous turn (i.e. this isn't their first message in this session).
        resumed = len(session.history) > 0 and not session.is_complete()

        session.history.append({"role": "user", "text": message, "ts": str(time.time())})

        # 1. Deterministic slot extraction — fills whichever slots are open.
        if not session.slots.get("platform"):
            platform = self._extract_platform(message)
            if platform:
                session.slots["platform"] = platform

        if session.slots.get("platform") and not session.slots.get("goal"):
            options = GOAL_OPTIONS.get(session.slots["platform"], [])
            goal = self._extract_goal(message, options)
            if goal:
                session.slots["goal"] = goal

        if not session.slots.get("quantity"):
            quantity = self._extract_quantity(message)
            if quantity:
                session.slots["quantity"] = quantity

        if not session.slots.get("target_url"):
            url = self._extract_url(message)
            if url:
                # Phase 5A: validate format before accepting the slot value.
                validation = validate_url(url)
                if validation.is_valid_format:
                    session.slots["target_url"] = url
                    session.slots["target_url_platform"] = validation.platform
                    session.slots["target_url_resource_type"] = validation.resource_type


        session.touch()

        # 2. If information is still missing, ask ONLY the next required question.
        if not session.is_complete():
            next_q = self._next_question(session)
            session.history.append({"role": "ai", "text": next_q["reply"], "ts": str(time.time())})
            if resumed:
                summary = self._collected_summary(session)
                prefix = f"Welcome back. {summary} ".strip() + " " if summary else "Welcome back — picking up where we left off. "
            else:
                prefix = ""

            data: Dict[str, Any] = {
                "user_id": user_id,
                "memory_state": dict(session.slots),
                "stage": session.stage,
            }

            # Phase 5B: once platform+goal+quantity are known (i.e. we are
            # now asking for target_url, or anything beyond it), attach a
            # read-only wallet readiness advisory. Never blocks the flow;
            # get_advisory() degrades to None on any failure.
            reply_text = f"{prefix}{next_q['reply']}"
            if self.wallet_advisor and session.slots.get("platform") and session.slots.get("quantity"):
                advisory = self.wallet_advisor.get_advisory(
                    user_id=user_id,
                    service_type=session.slots["platform"],
                    quantity=session.slots["quantity"],
                )
                if advisory:
                    data["wallet_advisory"] = advisory
                    reply_text = f"{reply_text} {WalletReadinessAdvisor.format_message(advisory)}"

            return {
                "status": "needs_info",
                "reply": reply_text,
                "choices": next_q["choices"],
                "data": data,
            }


        # 3. All required slots collected — delegate final plan generation,
        #    safety validation, and provider normalization to the existing
        #    production orchestrator. We do NOT re-implement that logic here.
        synthesized_prompt = (
            f"Platform/category: {session.slots['platform']}. "
            f"Goal: {session.slots['goal']}. "
            f"Quantity: {session.slots['quantity']}. "
            f"Target URL: {session.slots['target_url']}."
        )
        brain_response = self.orchestrator.process_prompt(
            prompt=synthesized_prompt,
            language=language,
            available_providers=available_providers,
            memory_state=dict(session.slots),
        )

        if brain_response.get("status") == "needs_info":
            # The orchestrator's own LLM pass found a gap our deterministic
            # extraction missed (e.g. ambiguous platform). Surface its
            # question but keep the session state intact so the user is
            # never asked to restart from scratch.
            session.history.append({"role": "ai", "text": brain_response.get("reply", ""), "ts": str(time.time())})
            return {
                "status": "needs_info",
                "reply": brain_response.get("reply", "Could you clarify a detail?"),
                "choices": [],
                "data": {
                    "user_id": user_id,
                    "memory_state": dict(session.slots),
                    "stage": session.stage,
                },
            }

        # 4. Conversation completion (the caller is responsible for calling
        #    `complete_session()` once the downstream wallet/routing checks
        #    have actually succeeded — this keeps the session resumable if
        #    e.g. the wallet balance turns out to be insufficient).
        session.history.append({"role": "ai", "text": brain_response.get("reply", ""), "ts": str(time.time())})

        return {
            "status": "complete",
            "reply": brain_response.get("reply", "Your campaign is ready."),
            "plan": brain_response.get("plan"),
            "data": {"user_id": user_id},
        }
