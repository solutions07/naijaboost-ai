# NAIJABOOST AI - KNOWLEDGE MANIFEST

## 1. Meta Information
- **Knowledge Base Version**: 1.0.0
- **Creation Date**: 2026-08-01
- **Governance Version**: 1.0

## 2. Supported Domains
- `music`: Music Promotion & Streaming Growth
- `social_media`: Social Media Engagement (Followers, Likes, Views)
- `business`: Business Growth & B2B Lead Generation
- `personal_brand`: Influencer & Personal Branding
- `wallet`: Wallet Funding & Balance Management
- `payments`: Payment Processing & Security
- `campaigns`: Campaign Execution & Delivery
- `platforms`: Platform-specific Guidelines (Instagram, YouTube, etc.)
- `policies`: Terms of Service & Acceptable Use

## 3. Supported Intents
- `query.pricing`: Pricing and cost inquiries.
- `query.status`: Campaign or wallet status tracking.
- `action.recommend`: Requests for strategy or campaign recommendations.
- `action.troubleshoot`: Problem resolution and support.
- `informational.policy`: Questions about rules, guarantees, and policies.

## 4. Supported Languages
- English (en-NG)
- English (en-US)
- Nigerian Pidgin (en-NG-pidgin)

## 5. AI Compatibility Matrix
| Integration Target | Compatibility Status | Format |
| :--- | :--- | :--- |
| **Floating AI** | Ready | JSON / YAML |
| **Dashboard AI** | Ready | JSON / YAML |
| **OpenAI (GPT-4)** | Ready | JSON Schema |
| **Gemini (Pro/Ultra)** | Ready | JSON Schema |
| **LangChain** | Ready | Document Loaders |
| **LlamaIndex** | Ready | JSON / MD Loaders |
| **Vector DB (Pinecone, Chroma)** | Ready | Embeddable JSON Objects |

## 6. Future Expansion Policy & Change Log
- **Policy**: All new knowledge objects MUST conform to the schema defined in `schemas/knowledge_object.schema.json`.
- **Change Log**:
  - `[2026-08-01]` - v1.0.0: Initial Knowledge Architecture established (CLP Stage 1.5).
