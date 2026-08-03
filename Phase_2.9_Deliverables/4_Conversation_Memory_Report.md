# Conversation Memory Report
**Status**: Active.
In-memory state management (`ACTIVE_SESSIONS`) has been implemented in `main.py`. The Orchestrator now checks the previous state and responds with `needs_info` if critical fields (URL, Quantity) are missing. Memory is flushed only upon successful campaign plan generation.