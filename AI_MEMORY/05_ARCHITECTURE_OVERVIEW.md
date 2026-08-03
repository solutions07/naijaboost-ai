# 05_ARCHITECTURE_OVERVIEW.md
# NaijaBoost AI — Full System Architecture

> **PURPOSE**: Provides any Planning or Coding AI with a complete understanding of the system architecture, database models, API structure, service modules, and infrastructure.
>
> **CANONICAL SOURCE**: `GOVERNANCE/ARCHITECTURE_REGISTRY.md`

---

## 1. HIGH-LEVEL ARCHITECTURE

```
┌──────────────────────────────────────────────────────────────────┐
│                        USERS (Browser)                          │
│                   landing.html / index.html                     │
└───────────────────────────┬──────────────────────────────────────┘
                            │ HTTPS
┌───────────────────────────▼──────────────────────────────────────┐
│                     Google Cloud Run                             │
│                     (europe-west1)                                │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │              FastAPI Application (main.py)                  │ │
│  │  ┌──────────┐ ┌──────────────┐ ┌────────────────────────┐  │ │
│  │  │ Auth     │ │ Wallet       │ │ AI Brain Orchestrator  │  │ │
│  │  │ Engine   │ │ Engine       │ │ (OpenAI + Google GenAI)│  │ │
│  │  └──────────┘ └──────────────┘ └────────────────────────┘  │ │
│  │  ┌──────────────────────────────────────────────────────┐   │ │
│  │  │         Campaign Execution Service                    │   │ │
│  │  │  (Two-Phase Wallet Reservation + Dispatch Routing)    │   │ │
│  │  └──────────────────────┬───────────────────────────────┘   │ │
│  │                         │                                    │ │
│  │  ┌──────────────────────▼───────────────────────────────┐   │ │
│  │  │    Enterprise Intelligent Provider Router (EIPR)      │   │ │
│  │  │    (Smart Profit Engine + Heuristic Scoring)          │   │ │
│  │  └──────────────────────┬───────────────────────────────┘   │ │
│  │                         │                                    │ │
│  │  ┌──────────────────────▼───────────────────────────────┐   │ │
│  │  │    Provider Abstraction Layer (PAL)                    │   │ │
│  │  │    (14 SMM Partner Clients via BasePALClient)         │   │ │
│  │  └──────────────────────┬───────────────────────────────┘   │ │
│  └─────────────────────────┼───────────────────────────────────┘ │
│                            │ HTTP APIs                           │
└────────────────────────────┼─────────────────────────────────────┘
                             │
         ┌───────────────────┼───────────────────┐
         ▼                   ▼                   ▼
   ┌──────────┐      ┌──────────┐       ┌──────────────┐
   │ Cloud SQL│      │ Supabase │       │ 14 External  │
   │ Postgres │      │ Auth     │       │ SMM Provider  │
   │ (Models) │      │ (OAuth)  │       │ APIs          │
   └──────────┘      └──────────┘       └──────────────┘
         ▲
         │
   ┌─────┴──────┐
   │  Paystack   │
   │  Webhooks   │
   └─────────────┘
```

---

## 2. DATABASE MODELS (`models.py`)

| Model | Table Name | Purpose | Key Fields |
| :--- | :--- | :--- | :--- |
| `User` | `users` | Primary user identity | PK: `NB-XXXX` or UUID, email, provider |
| `Wallet` | `user_wallets` | Financial tracking | `balance_ngn`, `balance_usd`, `reserved_balance` |
| `WalletTransaction` | `wallet_transactions` | Immutable ledger | amount, type, reference, timestamp |
| `Campaign` | `campaigns` | AI-generated campaign definitions | user_id, platform, status, total_cost |
| `Order` | `orders` | Provider dispatch orders | campaign_id, provider, external_order_id |
| `ExecutionAudit` | `execution_audits` | Immutable log of provider API calls | order_id, balance_snapshot, response |

**Source**: `GOVERNANCE/ARCHITECTURE_REGISTRY.md` (Section 1), `models.py`

---

## 3. CORE API MODULES

| Module | File | Purpose |
| :--- | :--- | :--- |
| API Entrypoint | `main.py` | FastAPI app, middleware, all route definitions |
| Authentication Engine | `auth_engine.py` | JWT verification, session handling, password hashing |
| Wallet Engine | `wallet_engine.py` | NGN/USD conversions, wallet queries, transaction history |
| Routing Engine | `routing_engine.py` | Core router for distributing tasks |
| AI Brain Orchestrator | `ai_brain_orchestrator.py` | AI-driven logic, campaign generation, LLM interface |
| SMM Logic Engine | `smm_logic_engine.py` | Centralized business logic for SMM platform rules |

---

## 4. SERVICE LAYER (`services/`)

### 4.1 Core Services (Individual Files)

| Service | File | Purpose |
| :--- | :--- | :--- |
| Campaign Execution | `services/campaign_execution.py` | Two-phase wallet reservation + SMM dispatch |
| Identity Reconciliation | `services/identity_reconciliation.py` | Clone & Swap UUID/email deduplication |
| JIT Sync Helper | `services/sync_helper.py` | Supabase → local Postgres user sync |
| Payment Gateway | `services/payment_gateway.py` | Paystack integration, webhook parsing |
| Provider Orchestrator | `services/provider_orchestrator.py` | High-level external provider logic |
| Supabase Client | `services/supabase_client.py` | Python wrapper for Supabase Auth APIs |
| Enterprise Message Bus | `services/bus.py` | Event-driven `EnterpriseBusinessEvent` pub/sub |
| Campaign Subscriber | `services/campaign_subscriber.py` | Handles webhook completions and refunds |
| Bootstrap Events | `services/bootstrap_events.py` | Wires up enterprise event subscriptions |

### 4.2 Enterprise Platform Modules (Directories)

| Module | Path | Phase | Files |
| :--- | :--- | :--- | :--- |
| Provider Abstraction Layer | `services/pal/` | 11.0–11.1 | registry.py, interface.py, models.py, exceptions.py, bootstrap.py |
| Enterprise Event Gateway | `services/eeg/` | 11.3 | gateway.py, security.py, audit.py, models.py, bus.py |
| Intelligent Provider Router | `services/eipr/` | 11.4 | router.py, scoring.py, profit.py, discovery.py, learning.py, models.py, catalog.py |
| Experience Platform | `services/exp/` | 12 | translator.py, notifications.py, timeline.py, ai.py, api.py |
| Operations & Monitoring | `services/omp/` | 12.1 | dashboard.py, metrics.py, alerts.py, console.py, audit.py, readiness.py, dependencies.py, api.py |
| Intelligence Platform | `services/eip/` | 12.2–12.3 | warehouse.py, bi.py, executive.py, forecasting.py, providers.py, customers.py, reporting.py, catalog.py, kpi.py, api.py |
| AI Decision Platform | `services/eadp/` | 13–13.1 | recommendations.py, explanations.py, feedback.py, policy.py, ledger.py, quality.py, models_mgmt.py, safety.py, observability.py, api.py |
| Integration & Automation | `services/eiap/` | 14–14.1 | hub.py, automation.py, registry.py, webhooks.py, recovery.py, governance.py, observability.py, catalog.py, api.py, connectors/ |
| Reliability & Resilience | `services/eprr/` | 15–15.1 | resilience.py, retry.py, coordination.py, disaster_recovery.py, slm.py, capacity.py, chaos.py, knowledge.py, dashboard.py, observability.py, api.py |
| Governance & Lifecycle | `services/epgl/` | 16–16.1 | configuration.py, release.py, features.py, policy.py, compliance.py, ecas.py, standards.py, registry.py, lifecycle.py, dashboard.py, api.py |
| Multi-Tenant Platform | `services/emtp/` | 17–17.1 | tenant.py, boundary.py, isolation.py, organization.py, iam.py, licensing.py, ai_governance.py, security.py, scalability.py, trge.py, tmpf.py, observability.py, api.py |
| Extension & Marketplace | `services/eemp/` | 18–18.1 | framework.py, sdk.py, manifest.py, security.py, marketplace.py, billing.py, ecosystem.py, portal.py, eece.py, eetf.py, governance.py, observability.py, api.py |
| AI Agent Orchestration | `services/eaaop/` | 19–19.1 | orchestrator.py, registry.py, contract.py, memory.py, communication.py, model_governance.py, security.py, eapre.py, eakg.py, marketplace.py, governance.py, observability.py, api.py |
| Autonomous Intelligence | `services/eaiop/` | 20 | goals.py, okr.py, optimization.py, decision.py, business_sim.py, policy_sim.py, learning.py, edtf.py, eogr.py, dashboard.py, governance.py, observability.py, api.py |
| Industry Solution Framework | `services/eisf/` | 21 | templates.py, packs.py, mapping.py, configuration.py, deployment.py, marketplace.py, success.py, eslm.py, eceb.py, catalog.py, governance.py, observability.py, api.py |
| Interoperability & Federation | `services/eifp/` | 22 | registry.py, gateway.py, identity.py, exchange.py, events.py, policy.py, ai_fed.py, efte.py, efdar.py, catalog.py, governance.py, observability.py, api.py |
| Knowledge Federation | `services/ekifp/` | 23 | registry.py, discovery.py, versioning.py, graph.py, reasoning.py, ai_knowledge.py, exchange.py, ekpe.py, ekqf.py, catalog.py, governance.py, observability.py, api.py |
| Distributed Operations | `services/edoep/` | 24 | orchestrator.py, collaboration.py, process_engine.py, work_management.py, resource_coordination.py, cross_enterprise.py, continuity.py, eodc.py, eaee.py, catalog.py, governance.py, observability.py, api.py |
| Strategic Portfolio | `services/espvmp/` | 25–25.1 | strategy.py, portfolio.py, investment.py, value.py, resource_planning.py, risk.py, esie.py, ebraf.py, catalog.py, dashboard.py, governance.py, observability.py, api.py |

### 4.3 SMM Partner Clients (`services/smm_partners/`)

All 14 clients inherit from `BaseSMMClient` (`base.py`):

| Client | File |
| :--- | :--- |
| GodSMM | `godsmm_client.py` |
| YoYoMedia | `yoyomedia_client.py` |
| PRM4U | `prm4u_client.py` |
| JustAnotherPanel (JAP) | `jap_client.py` |
| Peakerr | `peakerr_client.py` |
| Owlet | `owlet_client.py` |
| MoreThanPanel (MTP) | `mtp_client.py` |
| NiceSMMPanel | `nicesmmpanel_client.py` |
| InstantFans | `instantfans_client.py` |
| LikesNG | `likesng_client.py` |
| IndoSMM | `indosmm_client.py` |
| JasaSMM | `jasasmm_client.py` |
| SMMKings | `smmkings_client.py` |
| SMMMain | `smmmain_client.py` |

---

## 5. FRONTEND ARCHITECTURE (`templates/`)

| Template | Purpose |
| :--- | :--- |
| `landing.html` (80KB) | Public landing page with Floating AI assistant, trust section, testimonials |
| `index.html` (37KB) | Authenticated dashboard with AI-first conversational workspace |
| `auth_callback.html` | OAuth callback handler |
| `reset_password.html` | Password reset form |
| `components/base/styles.html` | Shared CSS design system |
| `components/base/scripts.html` | Shared JavaScript |
| `components/cards/` | Wallet bar, transaction history, AI results cards |
| `components/modals/` | Fund wallet, payment success/failure, payment required |
| `components/loaders/` | Full page loader, skeleton loader |
| `components/notifications/` | Toast notification engine |
| `components/errors/` | Error page |
| `emails/` | Email templates (verification, password reset) |

### Design System
- **Document**: `Enterprise_Design_System_v1.md`
- **Component Registry**: `Design_System_Component_Registry.md`
- **Style**: Dark-themed, glass-morphic, AI-first
- **Colors**: Deep Space Black (`#0F121A`), Boost Orange (`#FB9129`), Emerald Green (`#10B981`)
- **Fonts**: Inter (body), Outfit (headings)
- **Layout**: AI Chat Canvas (800px max-width, center), collapsible sidebar, top wallet bar

---

## 6. INFRASTRUCTURE

| Component | Details |
| :--- | :--- |
| **Container Image** | `gcr.io/$PROJECT_ID/naijaboost-ai` |
| **Runtime** | Uvicorn on port 8080 |
| **Base Image** | `python:3.12-slim` |
| **Security** | Non-privileged user (`naijaboost`, UID 1000) |
| **Secrets** | Managed via Google Secret Manager (DATABASE_URL, PAYSTACK keys, OPENAI key, JWT_SECRET, Supabase keys) |
| **Logging** | `CLOUD_LOGGING_ONLY` via Cloud Build |
| **Migrations** | Alembic (`alembic/versions/`) |

---

## 7. KNOWLEDGE BASE (`knowledge_base/`)

| Directory | Contents |
| :--- | :--- |
| `domains/` | `music_promotion.json`, `social_media_growth.json` |
| `schemas/` | `knowledge_object.schema.json` |
| `intents/` | `intent_taxonomy.yaml` |
| `routing/` | `conversation_routing.json` |
| `recommendations/` | `ai_recommendation_logic.yaml` |
| `KNOWLEDGE_MANIFEST.md` | Governance and compatibility matrix |

---

*Generated: 2026-08-03 | AI_MEMORY System v1.2 (FINAL LOCK) | Auditor: Claude Opus 4.6 (Thinking)*
