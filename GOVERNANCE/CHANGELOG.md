# CHANGELOG

All notable changes, bug fixes, and production deployments to the NaijaBoost AI platform will be documented in this file.

## [Unreleased]
### Added
- Phase 25: Enterprise Strategic Portfolio & Value Management Platform (ESPVMP) architecture phase active.
- Phase 24.1: Enterprise Distributed Operations & Execution Platform (EDOEP) completed.
- Phase 11.1: Enterprise PAL Core Implementation completed.
- Phase 11.0: Enterprise Provider Abstraction Layer (PAL) Architecture approved.
- Phase 10.3: Production Baseline Certification.
- Phase 10.2: Production Deployment of Campaign Execution Engine to Cloud Run.
- Phase 10.1: Campaign Execution Verification and Certification.
- Phase 10.0: Enterprise Campaign Execution Engine models and wallet reservation logic.
- Phase G1.4: Governance Engine Lock & Transition back to Phase 10.0.
- Phase G1.3: Enterprise Governance Acceptance Test and Simulation.
- Phase G1.2: Enterprise Governance Enforcement Engine workflow and rules.
- Phase G1.1: Enterprise Project Governance Engine folder structure and mandatory SSOT documents.

## [2026-07-29] - Production Deployment (Revision `naijaboost-ai-00064-6sq`)
### Fixed
- **Identity Fragmentation Bug**: Repaired the critical bug causing legacy users to see `₦0.00` upon logging in. The system now uses a "Clone & Swap" transaction to permanently bridge the new Supabase UUID to the legacy wallet pointer without schema destruction.
- **JIT Provisioning Crashes**: Stopped `ensure_local_user_synced` from crashing due to `users.email` unique constraint violations when legacy users attempted to sign in.

## [2026-07-27] - Production Deployment
### Fixed
- **Dashboard Synchronization**: Ensured the Wallet Summary widget accurately mirrors the Dashboard Header balance. Both now strictly pull from the same internal state.
- **Transaction History Visibility**: Verified that Phase 8.6 repairs successfully display Wallet Transactions immediately after successful Paystack top-ups.
- **Supabase Email Verification**: Corrected the registration endpoint to use `supabase_client.auth.sign_up()`, successfully triggering the verification email flow.
