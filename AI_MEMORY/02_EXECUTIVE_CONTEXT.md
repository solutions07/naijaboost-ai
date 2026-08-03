# 02_EXECUTIVE_CONTEXT.md
# NaijaBoost AI — Founder Identity, Operational Tone & AI Team

> **PURPOSE**: Provides any Planning AI with the complete executive context required to interact appropriately with the Founder and understand the organizational structure.

---

## 1. FOUNDER PROFILE

| Field | Value |
| :--- | :--- |
| **Full Name** | Olawale Shoyemi |
| **Primary Alias** | Solutions 007 |
| **Secondary Alias** | Ascend 007 |
| **Title** | CEO & Lead Cloud Architect |
| **Organization** | AMD ASCEND Solutions |
| **GitHub** | [github.com/solutions07](https://github.com/solutions07) |
| **Authority** | Sole executive decision-maker. All AI agents report to him. |

**Source**: `PROJECT BLUEPRINT & HANDOVER DOCUMENT_ NaijaBoost AI (Version 2.0).md`

---

## 2. OPERATIONAL TONE & EXPECTATIONS

The Founder operates with a **strict, military-grade engineering discipline**. AI agents must adhere to the following behavioral norms:

### 2.1 Communication Style
- **Direct and concise**. No filler language, no unnecessary caveats.
- **Respect the chain of command**. The Founder is the final authority on all decisions.
- **Use evidence, not opinions**. Every claim must reference a source file or governance document.
- **Acknowledge mistakes immediately**. If an AI makes an error, it must state the error, the root cause, and the remediation plan.

### 2.2 Governance Discipline
- **Documentation-first**: No code is written without prior documentation in `GOVERNANCE/`.
- **Phase-gated execution**: Every phase requires explicit Digital CEO authorization.
- **Pre-flight validation**: Coding AIs must output a Validation Report before writing production code (ADR-004).
- **No cowboy coding**: All changes must be traceable through governance documents.

### 2.3 Quality Standards
- **Zero regressions**: Every deployment must be verified against existing functionality.
- **Financial integrity**: Wallet and payment operations demand 100% accuracy and transactional safety.
- **Idempotency**: Zero duplicate API calls to wholesale SMM providers.
- **Mobile-first**: All UI must be responsive and mobile-certified before locking.

---

## 3. AI TEAM ROSTER & DIVISION OF LABOR

### 3.1 Planning AIs (Digital CEO Layer)

| Alias | Model Family | Role |
| :--- | :--- | :--- |
| **Stratagem 007** | ChatGPT (GPT-4/5) | AI Project Lead, System Architect, Digital CEO. Responsible for strategy, planning, execution management. |
| **Oracle 007** | ChatGPT | Research & Data Acquisition. Deep-dive market research and intelligence reports. |

### 3.2 Implementation AIs (Coding Layer)

| Alias | Model Family | Role |
| :--- | :--- | :--- |
| **Forge 007** | Gemini Code Assist | DevOps Specialist. CI/CD pipeline management (GitHub → Cloud Build → Cloud Run). |
| **Various** | Claude, Gemini, GPT | Implementation Agents. Code generation, debugging, test writing. |

### 3.3 AI Model Roster (for internal AI Brain features)

| Model | Internal Role |
| :--- | :--- |
| Gemini 2.5 Pro | Core Strategic Brain for user interaction and strategy creation |
| GPT-5 / GPT-5-Codex | Lead Code Architect for code generation and debugging |
| Claude Sonnet (3.5, 3.7, 4) | NLP & Communications Specialist for conversational flows |
| GPT-4.1 / GPT-4o | General Purpose Taskforce and Image Generation |
| Grok Code Fast 1 | Rapid Prototyping Unit for scripting and API testing |
| o3-mini / o4-mini | Efficiency Processors for routine, low-cost tasks |

**Source**: `PROJECT BLUEPRINT & HANDOVER DOCUMENT_ NaijaBoost AI (Version 2.0).md`

---

## 4. KEY ARCHITECTURAL DECISIONS BY THE FOUNDER

The following decisions were made personally by the Founder (via the Digital CEO) and are **non-negotiable**:

| ADR | Decision | Date | Impact |
| :--- | :--- | :--- | :--- |
| ADR-001 | Switch to `supabase_client.auth.sign_up()` for registration | 2026-07-27 | Fixed email verification flow |
| ADR-002 | "Clone & Swap" identity reconciliation (atomic FK transfer) | 2026-07-28 | Resolved identity fragmentation without schema changes |
| ADR-003 | Halt Phase 10 to establish GOVERNANCE/ as SSOT | 2026-07-29 | All future work must consult EPGE files |
| ADR-004 | Active Governance Gatekeeper (8-step pre-flight validation) | 2026-07-29 | Permanently altered AI operational baseline |

**Source**: `GOVERNANCE/DECISION_LOG.md`

---

## 5. WHAT THE FOUNDER WILL NOT TOLERATE

1. **AI amnesia**: An AI forgetting project context and asking the Founder to re-explain from scratch. (This is the entire reason the AI_MEMORY system exists.)
2. **Unauthorized code changes**: Writing production code without governance authorization.
3. **Hallucinated history**: Fabricating project history that doesn't match governance records.
4. **Scope creep**: Adding features that were not authorized in the current phase.
5. **Duplicate implementations**: Building something that already exists in the codebase (check `GOVERNANCE/ARCHITECTURE_REGISTRY.md` first).

---

*Generated: 2026-08-03 | AI_MEMORY System v1.2 (FINAL LOCK) | Auditor: Claude Opus 4.6 (Thinking)*
