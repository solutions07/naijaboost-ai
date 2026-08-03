# Architecture Decision Log (Phase 2.9)
- **Decision 1**: Used `ACTIVE_SESSIONS` dictionary in `main.py` instead of immediate DB storage for fast prototyping of multi-turn flow.
- **Decision 2**: OpenAI schema expanded to support `needs_info` enum logic to prevent immediate rejection of underspecified prompts, allowing natural conversational flows.
- **Decision 3**: Frontend updated to use template literals for Proposal Card generation natively through JS, preserving the Phase 2.5 styling.