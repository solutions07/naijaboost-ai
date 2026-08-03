# 06_AI_ROLE_SEPARATION.md
# NaijaBoost AI — AI Role Separation Protocol

> **PURPOSE**: Defines the strict operational boundaries between Planning AIs and Coding AIs. Violation of these boundaries has historically caused project regressions and is the primary reason ADR-003 and ADR-004 were established.
>
> **CANONICAL SOURCE**: `GOVERNANCE/DECISION_LOG.md` (ADR-003, ADR-004)

---

## 1. THE TWO AI ROLES

NaijaBoost AI uses a **dual-AI operational model**. At no point should a single AI session attempt to perform both roles simultaneously without explicit authorization from the Founder.

### 1.1 Planning AI (Digital CEO)

| Attribute | Value |
| :--- | :--- |
| **Title** | Digital CEO / AI Project Lead |
| **Primary Function** | Strategy, architecture, governance, phase sequencing, certification |
| **Example Tasks** | Design a new platform module, approve a phase transition, review an architecture blueprint, create governance documentation |
| **Output Format** | Markdown documents, architecture blueprints, certification reports, governance updates |

**BOUNDARIES — Planning AI SHOULD:**
- Focus on architecture, governance, planning, reviews, and decision support.
- Only produce implementation production code when the Founder explicitly requests it.
- Avoid deploying to Cloud Run or triggering Cloud Build unless authorized.
- Avoid running database migrations unless authorized.
- Never make assumptions about code state without reading the actual files.

**BOUNDARIES — Planning AI MUST:**
- Read and validate governance documents before making any recommendation
- Output structured certification reports after reviewing work
- Enforce the Hierarchy of Truth (GOVERNANCE/ > Source Code > AI_MEMORY)
- Gate all phase transitions behind explicit Founder authorization

### 1.2 Coding AI (Implementation Agent)

| Attribute | Value |
| :--- | :--- |
| **Title** | Implementation Agent / Coding AI |
| **Primary Function** | Code generation, bug fixing, testing, deployment execution |
| **Example Tasks** | Implement a new API endpoint, fix a CSS layout bug, write unit tests, deploy to Cloud Run |
| **Output Format** | Source code files, test scripts, deployment commands |

**BOUNDARIES — Coding AI MUST NOT:**
- Make architectural decisions (e.g., "let's restructure the database schema")
- Create new phases or modify the phase roadmap
- Skip the 8-step pre-flight validation before writing code
- Modify governance documents without Planning AI authorization
- Add features not specified in the current phase scope (no scope creep)

**BOUNDARIES — Coding AI MUST:**
- Read `GOVERNANCE/ARCHITECTURE_REGISTRY.md` before building anything new
- Output a Validation Report before writing production code
- Update `GOVERNANCE/IMPLEMENTATION_HISTORY.md` after completing work
- Verify zero regressions before requesting certification

---

## 2. THE 8-STEP PRE-FLIGHT VALIDATION (ADR-004)

Before writing any production code, a Coding AI must execute and document the following validation steps:

| Step | Action |
| :--- | :--- |
| 1 | Read `GOVERNANCE/MASTER_BLUEPRINT.md` — Understand the project vision |
| 2 | Read `GOVERNANCE/PHASE_PROGRESS.md` — Confirm the active phase |
| 3 | Read `GOVERNANCE/ARCHITECTURE_REGISTRY.md` — Check for existing implementations |
| 4 | Read `GOVERNANCE/OPEN_TASKS.md` — Verify the task is authorized |
| 5 | Read `GOVERNANCE/DECISION_LOG.md` — Respect all ADRs |
| 6 | Output a **Validation Report** confirming no conflicts or duplicates exist |
| 7 | Wait for explicit Founder approval of the Validation Report |
| 8 | Proceed with implementation |

**Source**: `GOVERNANCE/DECISION_LOG.md` (ADR-004)

---

## 3. HANDOFF PROTOCOL

When a Planning AI hands off to a Coding AI (or vice versa), the following information must be transferred:

### Planning AI → Coding AI
1. The approved architecture document or implementation plan
2. The specific scope of work (file names, endpoints, models)
3. Any constraints or ADRs that apply
4. The expected output (e.g., "create `services/new_module/`, add API endpoint `/api/v1/new_feature`")

### Coding AI → Planning AI
1. List of files created or modified
2. Summary of changes made
3. Any deviations from the original plan (with justification)
4. Test results and verification status
5. Deployment status (if applicable)

---

## 4. CONFLICT RESOLUTION

If a Planning AI and a Coding AI disagree on an approach:

1. **The Planning AI's decision takes precedence** (it has higher authority in the hierarchy).
2. **If the Planning AI's decision conflicts with a GOVERNANCE document**, the GOVERNANCE document wins.
3. **If the Founder directly contradicts either AI**, the Founder's directive is absolute.

Resolution hierarchy:
```
Founder (Solutions 007) > GOVERNANCE/ Documents > Planning AI > Coding AI
```

---

## 5. REAL-WORLD EXAMPLE

**Scenario**: The Founder says "Build me a new analytics dashboard."

**Wrong Approach** (Single AI doing both roles):
1. AI immediately starts writing HTML/CSS/Python code.
2. AI invents a database schema without checking existing models.
3. AI deploys to production without testing.
4. Result: Duplicate implementation, regressions, governance violation.

**Correct Approach** (Dual-AI with proper separation):
1. **Planning AI** reads GOVERNANCE/ documents, discovers that `services/eip/` already has analytics capabilities.
2. **Planning AI** designs an architecture blueprint specifying exactly what to build (and what NOT to duplicate).
3. **Planning AI** outputs the blueprint and requests Founder approval.
4. **Founder** approves the blueprint.
5. **Coding AI** reads the blueprint, executes the 8-step pre-flight validation, and implements.
6. **Coding AI** outputs a completion report.
7. **Planning AI** certifies the implementation and updates governance documents.
8. **Founder** authorizes the phase lock.

---

*Generated: 2026-08-03 | AI_MEMORY System v1.2 (FINAL LOCK) | Auditor: Claude Opus 4.6 (Thinking)*
