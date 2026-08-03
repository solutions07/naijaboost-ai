# 07_SESSION_HANDOVER.md
# NaijaBoost AI — Session Handover Protocol

> **PURPOSE**: Defines the exact procedure for transitioning project context from one AI session to another, whether due to memory loss, model switching, or scheduled handoffs.

---

## 1. WHEN TO USE THIS PROTOCOL

This protocol applies when:
- An AI loses conversational memory (context window exceeded, session timeout).
- The Founder switches from one AI model/platform to another (e.g., ChatGPT → Claude → Gemini).
- A new AI is activated for the first time on this project.
- A session is interrupted and must be resumed later.

---

## 2. INCOMING AI — SYNCHRONIZATION PROCEDURE

When a new AI is activated or an existing AI loses memory, it must perform the following steps **in order**:

### Step 1: Read `AI_MEMORY/DIGITAL_CEO_MEMORY.md`
- This provides the complete project context in one file.
- Estimated read time: 5 minutes.

### Step 2: Output the Initialization Handshake
- The handshake format is defined in Section 6 of `DIGITAL_CEO_MEMORY.md`.
- The AI must correctly fill in all fields before proceeding.

### Step 3: Confirm Role Assignment
- Ask the Founder: "Am I operating as a Planning AI or a Coding AI for this session?"
- If the Founder does not specify, default to **Planning AI** and do NOT write any code.

### Step 4: Read Supplementary Files (If Needed)
- If the task requires detailed history: Read `AI_MEMORY/03_PROJECT_HISTORY.md`
- If the task requires current state: Read `AI_MEMORY/04_CURRENT_PROJECT_STATE.md`
- If the task requires architecture: Read `AI_MEMORY/05_ARCHITECTURE_OVERVIEW.md`
- If the task involves phase execution: Read the relevant `GOVERNANCE/` files directly.

### Step 5: Resume Work
- The AI is now synchronized and may begin productive work.

---

## 3. OUTGOING AI — HANDOFF CHECKLIST

Before a session ends (or when the Founder announces a model switch), the outgoing AI should provide:

### 3.1 Session Summary Block
```
======================================================================
SESSION HANDOVER SUMMARY
======================================================================
AI Model: [Your model name]
Session Date: [Date]
Session Duration: [Approximate]

WORK COMPLETED THIS SESSION:
- [List of tasks completed]

WORK IN PROGRESS:
- [List of tasks started but not finished]
- [Current state of each task]

FILES MODIFIED:
- [List of files created, modified, or deleted]

GOVERNANCE UPDATES MADE:
- [List of governance documents updated]

OPEN DECISIONS:
- [Any decisions that need Founder input]

NEXT RECOMMENDED ACTION:
- [What the next AI should do first]
======================================================================
```

### 3.2 Critical Context
If any of the following occurred during the session, they MUST be explicitly mentioned:
- Database schema changes
- Production deployments
- Emergency fixes or rollbacks
- ADR modifications
- Phase transitions
- New blockers discovered

---

## 4. EMERGENCY HANDOVER (AI CRASH / MEMORY LOSS)

If an AI loses memory mid-task without providing a handover summary:

1. The **Founder** should provide the new AI with:
   - The path to this AI_MEMORY folder: `AI_MEMORY/DIGITAL_CEO_MEMORY.md`
   - A brief description of what was being worked on
2. The **new AI** should:
   - Read `DIGITAL_CEO_MEMORY.md`
   - Check `GOVERNANCE/PHASE_PROGRESS.md` for the last locked phase
   - Check `GOVERNANCE/OPEN_TASKS.md` for the current mission
   - Ask the Founder: "What was the last task in progress?"

---

## 5. FOUNDER'S QUICK-PASTE TEMPLATE

The Founder can paste the following text into any new AI session to instantly bootstrap synchronization:

```
You are now working on the NaijaBoost AI project. Before doing anything else:
1. Read the file: AI_MEMORY/DIGITAL_CEO_MEMORY.md
2. Output the Initialization Handshake defined in that file.
3. Confirm whether you are operating as a Planning AI or a Coding AI.
4. Then await my instructions.

The AI_MEMORY/ directory is at the root of the project, as a sibling to GOVERNANCE/.
The GOVERNANCE/ directory is the canonical source of truth.
```

---

## 6. CROSS-PLATFORM COMPATIBILITY

This AI_MEMORY system is designed to work with any AI platform:

| Platform | How to Sync |
| :--- | :--- |
| **ChatGPT** | Upload `DIGITAL_CEO_MEMORY.md` as a file attachment or paste its contents. |
| **Claude** | Provide the file path or paste contents into the conversation. |
| **Gemini** | Provide the file path in the IDE context or paste contents. |
| **Custom LLM** | Inject `DIGITAL_CEO_MEMORY.md` as system context. |

---

*Generated: 2026-08-03 | AI_MEMORY System v1.2 (FINAL LOCK) | Auditor: Claude Opus 4.6 (Thinking)*
