
### DASHBOARD PHASE 3 UPDATE (2026-08-04)
- Phases 3A, 3B, 3C, and 3D are complete.
- Dashboard features "The Campaign Express": A premium multi-train SVG animation replacing the old carousel.
- Phase 3E (Continuous Railway System) planning is complete. Next agent must implement overlapping trains so the railway is never empty.
- Phase 26 remains postponed. Focus is solely on Dashboard Phase 3E.
- Strict UI preservation rules apply: Language selector, chat input, microphone, and send button must remain visible.


# 08_MEMORY_INDEX.md
# NaijaBoost AI — Cross-Reference Index of All Project Documents

> **PURPOSE**: A comprehensive index of every significant document, directory, and artifact in the NaijaBoost AI repository. Use this to quickly locate any file without browsing the filesystem.

---

## 1. GOVERNANCE DOCUMENTS (Canonical Source of Truth)

| File | Path | Purpose |
| :--- | :--- | :--- |
| Master Blueprint | `GOVERNANCE/MASTER_BLUEPRINT.md` | Enterprise vision, core objectives, system architecture |
| Project Status | `GOVERNANCE/PROJECT_STATUS.md` | Component health overview, CLP status, active environments |
| Phase Progress | `GOVERNANCE/PHASE_PROGRESS.md` | Locked/completed/pending phases tracker |
| Implementation History | `GOVERNANCE/IMPLEMENTATION_HISTORY.md` | Chronological record of all engineering work |
| Decision Log (ADR) | `GOVERNANCE/DECISION_LOG.md` | Architectural Decision Records (ADR-001 through ADR-004) |
| Architecture Registry | `GOVERNANCE/ARCHITECTURE_REGISTRY.md` | Definitive index of existing codebase (anti-duplication) |
| Open Tasks | `GOVERNANCE/OPEN_TASKS.md` | Pending, blocked, and deferred work |
| Changelog | `GOVERNANCE/CHANGELOG.md` | Production deployment changelog |

---

## 2. AI_MEMORY DOCUMENTS (Synchronization Layer)

| File | Path | Purpose |
| :--- | :--- | :--- |
| Read First | `AI_MEMORY/00_READ_FIRST.md` | Entry point to the AI Memory system |
| Quick Sync | `AI_MEMORY/10_QUICK_SYNC.md` | 60-second executive briefing (read first) |
| Digital CEO Memory | `AI_MEMORY/DIGITAL_CEO_MEMORY.md` | Complete project synchronization — DNA, history, architecture, rules |
| Executive Context | `AI_MEMORY/02_EXECUTIVE_CONTEXT.md` | Founder identity and operational tone |
| Project History | `AI_MEMORY/03_PROJECT_HISTORY.md` | Detailed A-to-Z phase history |
| Current State | `AI_MEMORY/04_CURRENT_PROJECT_STATE.md` | Live snapshot of project status |
| Architecture | `AI_MEMORY/05_ARCHITECTURE_OVERVIEW.md` | Full system architecture and module index |
| AI Roles | `AI_MEMORY/06_AI_ROLE_SEPARATION.md` | Planning vs. Coding AI boundaries |
| Session Handover | `AI_MEMORY/07_SESSION_HANDOVER.md` | AI transition protocol |
| Memory Index | `AI_MEMORY/08_MEMORY_INDEX.md` | This file — cross-reference index |
| Discovery Report | `AI_MEMORY/09_DISCOVERY_REPORT.md` | Audit methodology and evidence log |

---

## 3. ROOT-LEVEL PROJECT DOCUMENTS

| File | Path | Purpose |
| :--- | :--- | :--- |
| Project Blueprint v2.0 | `PROJECT BLUEPRINT & HANDOVER DOCUMENT_ NaijaBoost AI (Version 2.0).md` | Original project blueprint with team roster and timeline |
| Enterprise Design System | `Enterprise_Design_System_v1.md` | Color palette, typography, glass design language, motion system |
| Component Registry | `Design_System_Component_Registry.md` | Definitive list of all UI components |
| Dashboard Blueprint | `Phase_UI_AI_First_Dashboard_Architecture_Blueprint.md` | AI-first dashboard architecture (20-section design) |
| Phase 1A Certification | `Phase_1A_Governance_Certification_Report.md` | Certification of the dashboard architecture |
| Strategic Brain | `strategic_brain.md` | AI content protocols (Content Filter, Scripting Engine, Visual Identity) |
| Architecture Inventory | `digital_ceo_architecture_inventory.md` | Full directory tree and services inventory (262KB) |
| Gemini Memory Log | `Gemini_memory _interaction _log.md` | Historical AI interaction log (947KB) |

---

## 4. CONFIGURATION & DEPLOYMENT FILES

| File | Path | Purpose |
| :--- | :--- | :--- |
| Dockerfile | `Dockerfile` | Container definition (python:3.12-slim, port 8080) |
| Cloud Build | `cloudbuild.yaml` | CI/CD pipeline (Build → Push → Deploy to Cloud Run) |
| Cloud Run Config | `cloud_run_config.yaml` | Cloud Run service configuration |
| Requirements | `requirements.txt` | Python dependencies (17 packages) |
| Requirements Dev | `requirements-dev.txt` | Dev dependencies |
| Alembic Config | `alembic.ini` | Database migration configuration |
| Pytest Config | `pytest.ini` | Test configuration |
| Docker Ignore | `.dockerignore` | Files excluded from Docker context |
| Git Ignore | `.gitignore` | Files excluded from Git |
| Supabase Schema | `supabase_schema.sql` | Supabase database schema (profiles, RLS, triggers) |

---

## 5. CORE SOURCE CODE

| File | Path | Purpose |
| :--- | :--- | :--- |
| FastAPI Entrypoint | `main.py` (43KB) | All routes, middleware, startup logic |
| Database Models | `models.py` (41KB) | SQLAlchemy ORM models |
| Auth Engine | `auth_engine.py` | JWT, sessions, password hashing |
| Wallet Engine | `wallet_engine.py` | NGN/USD balance, transactions |
| Routing Engine | `routing_engine.py` | Internal task distribution |
| AI Brain | `ai_brain_orchestrator.py` | LLM interface (OpenAI + Google GenAI) |
| SMM Logic | `smm_logic_engine.py` | Business logic for SMM rules |

---

## 6. PHASE DELIVERABLE DIRECTORIES

| Directory | Phase | Contents |
| :--- | :--- | :--- |
| `Phase_2.4_Deliverables/` | 2.4 | Enterprise Component Library reports |
| `Phase_2.5_Deliverables/` | 2.5 | Provider Intelligence UI reports |
| `Phase_2.6_Deliverables/` | 2.6 | AI Commerce Engine UI reports |
| `Phase_2.7_Deliverables/` | 2.7 | Dashboard Integration & Mobile reports |
| `Phase_2.8_Deliverables/` | 2.8 | Live Backend Integration reports (10 files) |
| `Phase_2.8A_Deliverables/` | 2.8A | Emergency Recovery reports |
| `Phase_2.9_Deliverables/` | 2.9 | AI Brain Activation reports |
| `Phase_2.9A_Deliverables/` | 2.9A | Production Stabilization reports |
| `Phase_2.9B_Deliverables/` | 2.9B | Demo Data Purge reports (10 files) |

Each deliverable directory contains 10 standardized reports:
1. Root Cause Analysis / Backend Integration Report
2. Files Modified
3. Production Audit Report
4. API Verification Report
5. Frontend Verification Report
6. Backend Verification Report
7. AI Orchestrator Verification
8. UI Screenshot Checklist
9. Cloud Run Deployment Report
10. Executive Certification / Phase Certification Report

---

## 7. KNOWLEDGE BASE (`knowledge_base/`)

| File | Path | Purpose |
| :--- | :--- | :--- |
| Knowledge Manifest | `knowledge_base/KNOWLEDGE_MANIFEST.md` | Governance, compatibility matrix, supported domains |
| Music Promotion | `knowledge_base/domains/music_promotion.json` | Music domain knowledge |
| Social Media Growth | `knowledge_base/domains/social_media_growth.json` | Social media domain knowledge |
| Knowledge Schema | `knowledge_base/schemas/knowledge_object.schema.json` | JSON Schema for knowledge objects |
| Intent Taxonomy | `knowledge_base/intents/intent_taxonomy.yaml` | Intent classification |
| Conversation Routing | `knowledge_base/routing/conversation_routing.json` | Routing rules |
| Recommendation Logic | `knowledge_base/recommendations/ai_recommendation_logic.yaml` | AI recommendation trees |

---

## 8. TEST SUITE (`tests/`)

| File | Purpose |
| :--- | :--- |
| `tests/conftest.py` | Pytest fixtures and configuration |
| `tests/test_wallet_engine_and_payments.py` | Wallet and payment tests |
| `tests/test_ai_orchestrator_and_endpoints.py` | AI brain and endpoint tests |
| `tests/test_auth_hardening.py` | Authentication security tests |
| `tests/test_deployment_config.py` | Deployment configuration tests |
| `tests/test_frontend_and_html_route.py` | Frontend route tests |
| `tests/test_live_production_auth.py` | Live production auth tests |
| `tests/test_smm_clients.py` | SMM provider client tests |

---

## 9. SMM PROVIDER RESEARCH DOCUMENTS

| File | Size | Provider |
| :--- | :--- | :--- |
| `godsmm.md` | 228KB | GodSMM catalog/docs |
| `yoyomediasmm.md` | 575KB | YoYoMedia catalog/docs |
| `peakerrsmm.md` | 217KB | Peakerr catalog/docs |
| `owlet_smm.md` | 225KB | Owlet catalog/docs |
| `justanotherpane.md` | 791KB | JAP catalog/docs |
| `nicesmmpanel.md` | 720KB | NiceSMMPanel catalog/docs |
| `morethanpanel._smm.md` | 205KB | MTP catalog/docs |
| `instant-fans_SMM Reseller Panel.md` | 672KB | InstantFans catalog/docs |
| `prm4u.md` | 66KB | PRM4U catalog/docs |
| `likes.ng_smm.md` | 10KB | LikesNG catalog/docs |
| `smmfollows.txt` | 989KB | SMMFollows catalog |
| `smmtrending.txt` | 790KB | SMMTrending catalog |
| `resellersmm.txt` | 587KB | ResellerSMM catalog |
| `service_catalog.json` | 4.7MB | Aggregated service catalog |

---

*Generated: 2026-08-03 | AI_MEMORY System v1.2 (FINAL LOCK) | Auditor: Claude Opus 4.6 (Thinking)*
