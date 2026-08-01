# MASTER BLUEPRINT

## Enterprise Vision
NaijaBoost AI is a fully autonomous, AI-driven Social Media Marketing (SMM) execution platform. It intelligently bridges the gap between digital marketing strategy and instantaneous execution by securely aggregating multiple wholesale SMM providers into a single, unified consumer platform.

## Core Objectives
1. **Financial Integrity**: Guarantee 100% accurate wallet ledgers and execution accountability.
2. **Autonomous Execution**: The AI must independently select, validate, and dispatch orders to the most cost-effective SMM providers.
3. **Identity Security**: Provide frictionless yet immutable identity linkage via robust OAuth and JWT strategies.
4. **Provider Abstraction**: A seamless routing engine that normalizes requests across a fragmented landscape of 13+ external panel APIs.

## Master System Architecture
- **Web UI**: Next.js / React (or Jinja2/FastAPI integrated).
- **Core API Engine**: FastAPI (Python).
- **Database**: PostgreSQL with strict SQLAlchemy ORM models.
- **Authentication**: Supabase (OAuth + Email).
- **Payment Gateway**: Paystack Webhooks.
- **AI Brain Orchestrator**: LLM-driven campaign generation and validation.
- **Dispatch Routing Engine**: Translates validated campaigns into external HTTP requests via unified `BaseSMMClient`.

## Strategic Directives
- Every feature must be documented in the Governance Engine prior to execution.
- No direct database manipulations are permitted in production without transactions.
- Zero duplicate API calls to wholesale providers (Strict Idempotency).
