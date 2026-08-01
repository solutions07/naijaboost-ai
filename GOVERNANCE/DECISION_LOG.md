# DECISION LOG (ADR)

This document records major architectural decisions, the reasoning behind them, and their impact on the system.

## ADR-004: Active Governance Gatekeeper
- **Decision**: Implemented an automated 8-step pre-flight validation workflow for the AI Agent. The agent must read governance docs and output a Validation Report before writing code.
- **Reason**: To transform the passive governance documentation into an active enforcement layer, guaranteeing that no duplicate code is written and sequencing is respected.
- **Date**: 2026-07-29
- **Approver**: Digital CEO (ChatGPT)
- **Impact**: Alters the operational baseline of the implementation agent permanently.

## ADR-003: Enterprise Project Governance Engine (EPGE)
- **Decision**: Halt Phase 10.0 implementation to establish a formal Governance folder (`GOVERNANCE/`) as the SSOT.
- **Reason**: To strictly enforce a documentation-first lifecycle, preventing duplicate implementations and regressions.
- **Date**: 2026-07-29
- **Approver**: Digital CEO (ChatGPT)
- **Impact**: All future engineering tasks must consult and update the EPGE files.

## ADR-002: Clone & Swap Identity Reconciliation
- **Decision**: Fix fragmented identities by safely transferring the `Wallet.user_id` Foreign Key to the new Supabase UUID inside an atomic transaction, rather than merging wallets or running destructive database schema changes.
- **Reason**: Enforces 100% financial integrity and referential safety. Prevents `users.email` unique constraint crashes during JIT provisioning.
- **Date**: 2026-07-28
- **Approver**: Digital CEO (ChatGPT)
- **Impact**: Resolved Phase 9.0. JIT sync now uses `IdentityResolutionService`.

## ADR-001: Supabase Authentication Switch
- **Decision**: Abandon the local `admin.create_user()` method and route all registration through `supabase_client.auth.sign_up()`.
- **Reason**: The Admin API bypassed Supabase's native Email Verification system, causing users to get stuck without a verification token.
- **Date**: 2026-07-27
- **Approver**: Digital CEO (ChatGPT)
- **Impact**: Fixed Phase 7.7. Registrations now correctly dispatch verification emails via Supabase SMTP.
