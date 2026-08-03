# ARCHITECTURE REGISTRY


======================================================================
GOVERNANCE UPDATE: PHASE 2.9B COMPLETION
DATE: 2026-08-02
======================================================================
✅ Phase 2.9B Certified & Locked
Status: Demo Data Purge & Live Backend Orchestration Successful
Deployed Build: Cloud Run
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.9A COMPLETION
DATE: 2026-08-02
======================================================================
✅ Phase 2.9A Certified & Locked
Status: Production Stabilization & UI Interaction Repair Successful
Deployed Build: Cloud Run
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.9 COMPLETION
DATE: 2026-08-02
======================================================================
✅ Phase 2.9 Certified & Locked
Status: Live AI Brain Activation & Backend Orchestration Successful
Deployed Build: Cloud Run
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.8A COMPLETION (EMERGENCY RECOVERY)
DATE: 2026-08-02
======================================================================
✅ Phase 2.8A Certified & Locked
Status: Emergency Production Recovery Successful
Deployed Build: Cloud Run
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.8 COMPLETION
DATE: 2026-08-02
======================================================================
✅ Phase 2.8 Certified & Locked
🛑 Awaiting Digital CEO Authorization for Next Phase
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.7 to 2.8 SYNCHRONIZATION
DATE: 2026-08-02
======================================================================
✅ Phase 2.7 Certified & Locked
🔄 Phase 2.8 Live Backend Integration (Sprint 1) [ACTIVE]
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.7 COMPLETION
DATE: 2026-08-02
======================================================================
✅ Phase 2.7 Certified & Locked
🛑 Awaiting Digital CEO Authorization for Phase 2.8
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.6 to 2.7 SYNCHRONIZATION
DATE: 2026-08-02
======================================================================
✅ Phase 2.6 Certified & Locked
🔄 Phase 2.7 Final Dashboard Integration & Mobile Certification [ACTIVE]
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.6 COMPLETION
DATE: 2026-08-02
======================================================================
✅ Phase 2.6 Certified & Locked
🛑 Awaiting Digital CEO Authorization for Phase 2.7
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.5 to 2.6 SYNCHRONIZATION
DATE: 2026-08-02
======================================================================
✅ Phase 2.5 Certified & Locked
🔄 Phase 2.6 AI Commerce Engine UI [ACTIVE]
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.5 COMPLETION
DATE: 2026-08-02
======================================================================
✅ Phase 2.5 Certified & Locked
🛑 Awaiting Digital CEO Authorization for Phase 2.6
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.4 to 2.5 SYNCHRONIZATION
DATE: 2026-08-02
======================================================================
✅ Phase 2.4 Certified & Locked
🔄 Phase 2.5 Provider Intelligence UI [ACTIVE]
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.4 COMPLETION
DATE: 2026-08-02
======================================================================
✅ Phase 2.4 Certified & Locked
🛑 Awaiting Digital CEO Authorization for Phase 2.5
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.3 to 2.4 SYNCHRONIZATION
DATE: 2026-08-02
======================================================================
✅ Phase 2.3 Certified & Locked
🔄 Phase 2.4 Enterprise Component Library [ACTIVE]
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.3
DATE: 2026-08-02
======================================================================
- Phase 2.3 Complete
- Conversational Workspace Certified
- Next Approved Phase: Phase 2.4 Enterprise Components
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.2
DATE: 2026-08-02
======================================================================
- Phase 2.2 Complete
- Enterprise Layout Engine Complete
- Next Approved Phase: Phase 2.3 AI Workspace Implementation
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 2.1
DATE: 2026-08-02
======================================================================
- Phase 2.1 Complete
- Enterprise Design System Certified
- Next Phase: 2.2 Enterprise Layout Engine
======================================================================



======================================================================
GOVERNANCE UPDATE: PHASE 1A CERTIFICATION
DATE: 2026-08-02
======================================================================
- Phase 1 Architecture Complete
- Governance Certified
- Dashboard Construction is now the active mission
- AI Knowledge Training remains pending
- Provider Intelligence remains pending
- Phase 26 remains paused
- Next Approved Phase: Enterprise Dashboard Construction
======================================================================


This document serves as the definitive index of the existing NaijaBoost AI codebase.
**RULE**: Before building any new feature, module, or database model, you must check this registry to prevent duplicate implementations.

## 1. Database Models (`models.py`)
| Model | Table Name | Purpose |
| :--- | :--- | :--- |
| `User` | `users` | Primary user identity (PK: `NB-XXXX` or UUID). |
| `Wallet` | `user_wallets` | Tracks available `balance_ngn` and `balance_usd`. |
| `WalletTransaction` | `wallet_transactions` | Immutable ledger of deposits, deductions, and refunds. |
| `Campaign` | `campaigns` | AI-generated campaign definitions. |
| `Order` | `orders` | Provider dispatch orders linked to a campaign. |
| `ExecutionAudit` | `execution_audits` | Immutable log of provider API calls and balance snapshots. |

## 2. Core API Modules
| Module | File | Purpose |
| :--- | :--- | :--- |
| **API Entrypoint** | `main.py` | FastAPI application, middleware, and route definitions. |
| **Authentication Engine** | `auth_engine.py` | JWT verification, session handling, password hashing. |
| **Wallet Engine** | `wallet_engine.py` | NGN/USD conversions, wallet queries, transaction history API. |
| **Routing Engine** | `routing_engine.py` | Core router for distributing tasks within the application. |
| **AI Brain Orchestrator** | `ai_brain_orchestrator.py` | Interface for AI-driven logic and capability generation. |
| **SMM Logic Engine** | `smm_logic_engine.py` | Centralized business logic for SMM platform rules. |

### Module 5: Enterprise Operations & Monitoring Platform (OMP)
- **Path**: `services/omp/`
- **Role**: Non-blocking platform observability (Health, Metrics, Alerts, Dependencies).
- **Coupling**: Loosely coupled. Reads `EnterpriseMessageBus`, polls internal state.

### Module 6: Enterprise Intelligence Platform (EIP)
- **Path**: `services/eip/`
- **Role**: Business Intelligence, Reporting, and Predictive Analytics.
- **Coupling**: Loosely coupled. Reads historical data warehouses.

### Module 7: Enterprise AI Decision Platform (EADP)
- **Path**: `services/eadp/`
- **Role**: Governed AI recommendation and explanation layer.
- **Coupling**: Loosely coupled. Exerts no direct control over transactional workflows.

### Module 8: Enterprise Integration & Automation Platform (EIAP)
- **Path**: `services/eiap/`
- **Role**: Centralized hub for external APIs, connectors, and workflow automation.
- **Coupling**: Loosely coupled. Interfaces with external systems safely without disrupting core engines.

### Module 9: Enterprise Platform Reliability & Resilience (EPRR)
- **Path**: `services/eprr/`
- **Role**: Platform-wide resilience, circuit breakers, standardized retries, and disaster recovery.
- **Coupling**: Loosely coupled. Enhances existing services without altering business logic.

### Module 10: Enterprise Platform Governance & Lifecycle (EPGL)
- **Path**: `services/epgl/`
- **Role**: Enterprise-wide configuration, releases, feature management, and lifecycle governance.
- **Coupling**: Loosely coupled. Operates purely on metadata, environments, and policies.

### Module 11: Enterprise Multi-Tenant Platform (EMTP)
- **Path**: `services/emtp/`
- **Role**: Tenant isolation, multi-org hierarchies, AI governance, and licensing.
- **Coupling**: Loosely coupled. Overlays multi-tenancy constraints on existing platforms.

### Module 12: Enterprise Extension & Marketplace Platform (EEMP)
- **Path**: `services/eemp/`
- **Role**: Secure extension framework, plugin SDK, marketplace publishing, and billing.
- **Coupling**: Loosely coupled. Allows third-party logic injection through sandboxed event hooks.

### Module 13: Enterprise AI Agent Orchestration Platform (EAAOP)
- **Path**: `services/eaaop/`
- **Role**: Multi-agent coordination, lifecycle, and memory management.
- **Coupling**: Loosely coupled. Integrates with EIAP for tools and EADP for inference.

### Module 14: Enterprise Autonomous Intelligence & Optimization Platform (EAIOP)
- **Path**: `services/eaiop/`
- **Role**: Goal management, continuous optimization, business simulation, and OKR tracking.
- **Coupling**: Loosely coupled. Sits atop the entire stack, utilizing EAAOP agents and EIP data.

### Module 15: Enterprise Industry Solution Framework (EISF)
- **Path**: `services/eisf/`
- **Role**: Packages the enterprise core into specific Industry Solutions via configuration templates without altering core logic.
- **Coupling**: Loosely coupled. Interfaces with all platforms via Configuration and the EEMP Marketplace.

### Module 16: Enterprise Interoperability & Federation Platform (EIFP)
- **Path**: `services/eifp/`
- **Role**: Secure federation framework enabling cross-organization interoperability, data exchange, and shared AI agents.
- **Coupling**: Loosely coupled. Extends EIP, EAAOP, and EMTP beyond the enterprise boundary.

### Module 17: Enterprise Knowledge & Intelligence Federation Platform (EKIFP)
- **Path**: `services/ekifp/`
- **Role**: Federated enterprise knowledge architecture enabling secure discovery, governance, and AI reasoning over shared organizational knowledge.
- **Coupling**: Loosely coupled. Extends EIFP, EAAOP, and EAIOP for cross-boundary intelligence.

### Module 18: Enterprise Distributed Operations & Execution Platform (EDOEP)
- **Path**: `services/edoep/`
- **Role**: Governed enterprise execution platform coordinating AI agents, humans, partners, and systems into a single operational model.
- **Coupling**: Loosely coupled. Extends EAAOP, EIFP, EKIFP, and EIP for distributed execution.

### Module 19: Enterprise Strategic Portfolio & Value Management Platform (ESPVMP) [DESIGN PHASE]
- **Path**: `services/espvmp/` (Planned)
- **Role**: Aligns corporate strategy, portfolios, investments, and measurable business value into one governed framework.
- **Coupling**: Loosely coupled. Extends EDOEP, EIP, and EMTP for strategic alignment and value tracking.

## 3. Micro-Services (`services/`)
| Service | File | Purpose |
| :--- | :--- | :--- |
| **Provider Abstraction** | `pal/` | The core Provider Abstraction Layer (Registry, Interface, Errors). |
| **Campaign Execution** | `campaign_execution.py` | Two-phase Wallet Reservation and Dispatch routing to SMM Partners. |
| **Identity Reconciliation** | `identity_reconciliation.py` | Handles "Clone & Swap" UUID/email deduplication. |
| **JIT Sync Helper** | `sync_helper.py` | Syncs Supabase logins into local Postgres users (calls Identity Recon). |
| **Payment Gateway** | `payment_gateway.py` | Paystack integration and webhook payload parsing. |
| **Provider Orchestrator** | `provider_orchestrator.py` | High-level orchestrator for external provider logic. |
| **Supabase Client** | `supabase_client.py` | Python wrapper for Supabase Auth APIs. |

## 4. External Integrations
| Partner | Client Class | File |
| :--- | :--- | :--- |
| **Base Provider** | `BaseSMMClient` | `services/smm_partners/base.py` |
| **YoYoMedia** | `YoYoMediaClient` | `services/smm_partners/yoyomedia_client.py` |
| **GodSMM** | `GodSMMClient` | `services/smm_partners/godsmm_client.py` |
| **Peakerr** | `PeakerrClient` | `services/smm_partners/peakerr_client.py` |
| **Owlet** | `OwletClient` | `services/smm_partners/owlet_client.py` |
| **JAP** | `JAPClient` | `services/smm_partners/jap_client.py` |
*(Plus 8 additional clients inheriting from `BaseSMMClient`)*
