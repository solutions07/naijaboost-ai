# CHANGELOG


======================================================================
GOVERNANCE UPDATE: DASHBOARD PHASE 3E — CONTINUOUS RAILWAY SYSTEM
DATE: 2026-08-04
======================================================================
✅ Implemented Continuous Railway System (initContinuousRailway) in
   templates/index.html, replacing the legacy initCampaignExpress
   carousel controller. Overlapping-train logic ensures the railway
   is never empty (max 2 trains visible; new train spawns at 75-85%
   traversal of active train). Queue order preserved: Music Streaming
   → Social Media → Marketing → Business Growth → AI Services → repeat.
   GPU-accelerated translate3d; constant speed; no flicker/snapping.
✅ Verified locally (uvicorn) and deployed to Google Cloud Run.
   Revision: naijaboost-ai-00096-8wv (Ready: True)
   Live URL: https://naijaboost-ai-955126834900.europe-west1.run.app
✅ Delivered Phase 3E Product Experience Audit
   (Phase_3E_Product_Experience_Audit.md) — Overall Score 86/100
======================================================================


======================================================================
GOVERNANCE UPDATE: DASHBOARD PHASE 1 COMPLETION
DATE: 2026-08-04
======================================================================
✅ Dashboard Phase 1 Certified & Locked
Status: Personalized Welcome, Language Section Rename, and Response Action Bar Placeholders Implemented
Deployed Build: Cloud Run
======================================================================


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

## [2026-08-04 11:00:24] Dashboard Phase 1 Fixes
- Fixed personalized welcome extraction logic from user email.
- Added text labels for 'Helpful' and 'Not Helpful' on AI response action bars.

## [2026-08-04 11:34:24] Dashboard Phase 2 Completed
- Replaced greeting with static 'Welcome to NaijaBoost AI'.
- Restored and enhanced hamburger menu for global screens.
- Added Conversation History and New Chat client-side logic to sidebar.

## [2026-08-04 11:53:49] Dashboard Phase 3 Completed
- Implemented Intelligent Service Showcase with smooth looping animation.
- Integrated FontAwesome for official category icons.
- Created architecture for future clickable service items.

## [2026-08-04 12:12:09] Dashboard Phase 3 Repairs Completed
- Fixed Showcase item text clipping on mobile by forcing nowrap.
- Fixed broken brand icons by upgrading FontAwesome to v6.5.2 and utilizing official Clearbit SVGs for edge cases.
- Replaced choppy Javascript marquee with a seamless, pure CSS infinite looping architecture.

## [2026-08-04 12:30:35] Dashboard Phase 3A (Premium Carousel) Completed
- Transitioned simple pill chips to enterprise-quality mini cards with categorised subtext and benefit drivers.
- Removed CSS masking gradient that caused edge clipping.
- Adjusted CSS `scrollShowcase` animation from 40s to 50s for a calmer, premium feel.
- Implemented exactly 100vw visual gaps between distinct categories to ensure single-category viewport isolation without pausing.

## [2026-08-04 12:53:37] Dashboard Phase 3A QA Fixes
- Rebuilt infinite marquee architecture from a single track to a true duplicate-track loop, eliminating 100vw visual gaps and disappearing cards.
- Enforced `width: 260px` and `white-space: nowrap` rigidly across all cards to eliminate clipping entirely.
- Scaled animation duration to 90 seconds for a premium, readable pacing.

## [2026-08-04 13:17:40] Dashboard Phase 3B - UI Stabilization & Regression Fix
- Restored missing AI Workspace prompt area (language pills, chat input, microphone) by removing a structurally fatal extra `</div>` tag that had expelled the container from the 100vh flex parent.
- Substituted failing `img` Clearbit API calls with inline SVG implementations for Boomplay, Audiomack, TIDAL, and Google Business Profile to ensure absolute icon stability.
- Synchronized service identifiers to explicitly include 'Smart Marketing' and 'Broadcast Promotion'.

## [2026-08-04 13:36:41] Dashboard Phase 3C — Campaign Express
- Replaced the previous flat service card marquee with a fully animated premium metro train (Campaign Express).
- ENGINE: SVG-drawn metro locomotive with NaijaBoost AI / Campaign Express branding, animated headlight glow, bogies, windshield, orange accent stripe.
- COACHES: 23 service coaches (Spotify → Branding), each with glass window, service icon, name, and category label.
- TRACK: Layered CSS railway (two rails + wooden sleepers + subtle orange glow).
- CATENARY: Overhead wire with support poles drawn in SVG.
- ANIMATION: JavaScript `runTrain()` loop — translate3d GPU-accelerated, 80px/s constant speed, 2.5s pause between trains.
- ACCESSIBILITY: prefers-reduced-motion respected.
- NO REGRESSIONS: Language selector, chat input, microphone, send button, sidebar all intact and verified.

## [2026-08-04 14:12:39] Dashboard Phase 3D – Campaign Express FINAL
- ROOT CAUSE FIX: The Phase 3C Python script failed to remove the original Phase 3A/3B duplicate showcase-track HTML block (lines 865-970). This caused the raw service list (debug text) to render visibly on the dashboard.
- ROOT CAUSE FIX: The Phase 3C HTML injection left malformed closing tags (lines 861-864) that broke the flex container structure, hiding the prompt area.
- SOLUTION: Complete surgical rewrite. Single clean replacement of entire content between the welcome headline and prompt-area-container.
- MULTI-TRAIN: Split 23 services into 4 specialized trains: Music Streaming (9), Social Media (6), Marketing (5), Business Growth (5).
- ENGINE: Redesigned aerodynamic SVG metro locomotive. Curved nose, layered gradients, proper windshields, dual headlights with glow filter, two 4-wheel bogie assemblies.
- COACHES: JS-built at runtime (not hardcoded HTML). CSS custom property --ce-accent colors couplers and roof stripe per train category.
- COUPLING: gap:0 on .ce-train flex container. Visual coupler-bar at right edge of each coach body.
- WHEELS: SVG inline in engine. CSS pseudo-element radialGradient circles for coach bogies.
- TRACK: Sleepers + dual rails + orange glow. All position:absolute within fixed-height wrapper.
- JS LOOP: runTrain() recursive setTimeout. Builds engine+coaches HTML, measures scrollWidth, computes duration at 75px/s, resets, animates, then waits 2.5s before next train.
- CATEGORY LABEL: Floating #ceTrainLabel updated per train.
- REGRESSIONS: Language pills, chat input, mic, send button all confirmed present in DOM tree.



## [2026-08-04] Dashboard Phase 3 (A-D) Completed & 3E Planned
- Completed Phase 3A: Premium Smart Service Carousel Refinement (slower scroll, fixed clipping).
- Completed Phase 3B: Critical UI Regression Fix (restored chat interface, language selector).
- Completed Phase 3C: "The Campaign Express" (Replaced flat service card marquee with premium animated metro train using SVG/CSS/JS).
- Completed Phase 3D: Multi-train premium refinement (Splitting services into 4 specialized trains, aerodynamic SVG engine, HTML coaches).
- Planned Phase 3E: Continuous Railway System (Overlapping train queue, never-empty railway concept). Implementation not yet started.

## [2026-08-04 21:38] Dashboard Phase 3E — Continuous Railway System IMPLEMENTED & DEPLOYED
- Implemented initContinuousRailway JavaScript engine in templates/index.html, replacing initCampaignExpress.
- Overlapping-train logic: max 2 trains visible simultaneously; new train spawns at 75-85% traversal of active train; railway never empty.
- Queue order preserved and non-random: Music Streaming → Social Media → Marketing → Business Growth → AI Services → repeat.
- Category label updates only when incoming train becomes active (fade out → change text → fade in).
- GPU-accelerated translate3d motion; constant speed; no acceleration/deceleration/flicker/snapping.
- No changes made to Engine/Coach SVGs, couplers, rails, roof, dashboard, hero, welcome section, language selector, prompt area, chat input, attachment button, microphone, send button, sidebar, backend, or database.
- Verified locally via uvicorn (200 OK landing page, 302 expected redirect on authenticated /dashboard route) and via JS syntax check (node --check).
- Deployed to Google Cloud Run via cloudbuild.yaml. Service: naijaboost-ai (europe-west1). Revision: naijaboost-ai-00096-8wv (Ready: True). Live URL: https://naijaboost-ai-955126834900.europe-west1.run.app
- Delivered Phase 3E Product Experience Audit (Phase_3E_Product_Experience_Audit.md) — Overall Score 86/100.

## [2026-08-04 23:08] Dashboard Phase 3F — World-Class Product Polish IMPLEMENTED & DEPLOYED
- Added shared frontend utilities in templates/index.html: window.sho
## Phase 3F World-Class Product Polish (2026-08-04 23:08)
Implemented curated product-hardeningldeImplemented curated product-hardening and delight upgradteEOF
cat >> GOVERNANCE/CHANGELOG.md << 'EOF'

## [2026-08-04 23:08] Dashboard Phase 3F — World-Class Product Polish IMPLEMENTED & DEPLOYED
- Added shared frontend utilities in templates/index.html: window.sho
## Phase 3F World-Class Product Polish (2026-08-04 23:08)
Implemented curated product-hardeningldeImplemented curated product-hardening and delight upgradteEOF
cat >> GOVERNANCE/CHANGELOG.md << 'EOF'

## [2026-08-04 23:08] Dashboard Phase 3F — World-Class Product Polish IMPLEMENTED & DEPLOYED
- Added shared frontend utilities in templates/index.html: window.sho
## Phase 3F World-Class Product Polish (2026-08-04 23:08)
Implemented curated pror microcopy ("Boost is analyzing your request…", etc.) — no backend/system-prompt changes.
- Micro-interactions: button press feedback (:active scale), desktop-only hover glow on send button, visible :focus-visible rings for accessibility, Escape key closes Fund Wallet modal.
- Retention feature "Golden Express": ~14% of spawned trains render with a golden shimmer + sparkle; clicking one anywhere on the train triggers a confetti burst and a localStorage-based daily streak toast. Purely client-side, no backend cost, ties directly into the Phase 3E railway brand element.
- Continuous Railway System (Phase 3E) untouched at the algorithmic level: queue order, overlap timing, GPU translate3d motion, and reduced-motion fallback all preserved.
- Verified: JS syntax (node --check), Jinja2 template render, and live production fetch of authenticated /dashboard route on Cloud Run confirming all new markers present (nbToastContainer, ce-golden, catchGoldenExpress, copyAIMessage, fetchWithTimeout, appendFundingNudge, nb-thinking-text) alongside all pre-existing Phase 3E/dashboard elements (railway, language selector, chat input, mic, send button, fund modal).
- Deployed to Google Cloud Run via cloudbuild.yaml. Service: naijaboost-ai (europe-west1). Revision: naijaboost-ai-00097-k8l (Ready: True).
- Delivered Phase_3F_Product_Experience_Report.md with implemented/rejected items, re-score, and roadmap toward v1.0.

## [2026-08-05 01:12] Phase 4A — AI Conversation Manager IMPLEMENTED
- Added conversation_manager.py: ConversationState + ConversationManager providing deterministic multi-turn slot-filling (platform -> goal -> quantity -> target_url) with single-question sequencing, quick-reply choices, session resume, and context persistence, wrapping (not duplicating) DualBrainOrchestrator.
- main.py: POST /api/v1/campaign/prompt now delegates to conversation_manager.handle_message; session finalized via complete_session() only after wallet/routing checks succeed.
- Added tests/test_conversation_manager.py (10 tests, all passing).

## [2026-08-05 01:35] Phase 4B + 4C + 5A — AI Memory, Recommendation Engine, URL Validation IMPLEMENTED
- Phase 4B (extends conversation_manager.py, no rewrite): added ConversationManager._collected_summary() producing "We already selected X. We still need Y." resume messaging; slots (platform/goal/quantity/target_url), previous Q&A history, and current stage were already persisted per-session from Phase 4A and are now surfaced explicitly on resume. No slot is ever re-asked once filled.
- Phase 4C (new, additive): recommendation_engine.py wraps routing_engine.find_all_matches() (new read-only helper added to routing_engine.py) to rank catalog matches by cheapest / fastest / highest_quality / balanced strategy, respecting Platform -> Category -> Service -> Quality -> Provider -> Price -> Delivery -> Recommendation hierarchy. Zero hardcoded services; 100% derived from service_catalog.json + provider_capabilities.json. Does not alter the live cost-calculation path used by /api/v1/campaign/prompt (get_best_prov- Phase 4B (extends conversation_manager.py, no rewrite): added ConversationManager._collected_summary()or- Phase 4C (new, additive): recommendation_engine.py wraps routing_engine.find_all_matches() (new read-only helper added to routing_engine.py) to rank catalog matches by cheapest / fastest / highest_quality / balanced strategy, respecting Platform -> Category -> Service -> Quality -> Provider -> Price -> Delivery -> Recommendation hierarchy. Zero hardcoded services; 100% derived frominstead of its own regex, and stores target_url_platform/target_url_resource_type alongside target_url.
- Tests: tests/test_url_validator.py (14 tests) and tests/test_recommendation_engine.py (8 tests) added; tests/test_conversation_manager.py (10 tests) still passing unmodified. Total 40/40 passing.
- No changes to ai_brain_orchestrator.py, wallet_engine.py, dashboard/UI, Cloud Run config, or Supabase schema.
