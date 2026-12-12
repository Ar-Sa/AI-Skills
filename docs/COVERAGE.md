# Coverage and acquisition backlog

Inventory snapshot: 2026-12-12; 90 skills cataloged. A listed category means the catalog has a relevant starting point; it does not mean every subtopic below is complete or verified in a live agent.

| Area | Current coverage | Highest-priority gaps |
| --- | --- | --- |
| Software engineering | Partial: general engineering, focused React, TypeScript, JavaScript language semantics, Node.js runtime and Fastify/FastAPI APIs, REST/interface and GraphQL schema design, version-aware Next.js, system design, database/Postgres, Redis, and Google Cloud SQL, cloud/DevOps including GCP Cloud Build/Cloud Run/Cloud Deploy, Docker image-build strategy, AWS CDK/database/container/SDK, Terraform style, Azure Container Apps and Azure Database for PostgreSQL deployment, MongoDB schemas, AI/MCP, debugging, TDD | Other API frameworks, dependency and performance maintenance |
| Website and mobile design | Partial: product/frontend design, mobile application development, upstream Flutter layout/routing, architecture, HTTP/JSON, and widget/integration test workflows, WCAG 2.2 web accessibility workflow | Design systems, research and usability tests, conversion/onboarding, React Native depth; selected Expo overview, project structure, router, UI, animation, and data-fetching workflows (no live runtime verification), visual regression, mobile accessibility and live browser/AT verification |
| Code review and QA | Partial: code review, general testing, expanded Playwright authoring and browser DevTools guidance, verification | database/mobile/accessibility/security/load tests, performance and memory analysis, bulk PR/release readiness |
| SEO and visibility | Partial: general SEO, technical SEO, local SEO, content briefs, international SEO, and comparison pages | Programmatic SEO depth, keyword/backlink research, Search Console adapters, and measured AI search visibility |
| Executive leadership | Partial: general executive leadership | Hiring, delegation, fundraising, board reporting, crisis management, detailed financial planning |
| Business operations | Partial: general operations, upstream pricing framework | Sales/CRM, cash flow, financial models, customer success, automation and KPI workflows |
| Entrepreneurship | Partial: idea generation and validation, customer discovery workflows | TAM/SAM/SOM, feasibility, competitor analysis, MVP and go-to-market detail |
| Investment research | Partial: research and analysis | Statement analysis, DCF, technical/quant, portfolios, ETFs/dividends, backtesting, timestamped data adapters |
| Marketing and growth | Partial: general growth, social content, upstream customer-research and pricing workflows | Paid ads, email, affiliate/referral, attribution, analytics and channel-specific campaign skills |
| Security | Partial: application security and AKS safeguards; credential-free MCP candidate catalog with explicit permission/risk metadata | Cloud/API/database/identity security, incident response, privacy, threat modeling, AI-agent security |
| Legal and compliance | Partial: general compliance and upstream GDPR data-mapping draft | CCPA/CPRA, SOC 2/ISO/NIST/PCI/HIPAA, EU AI Act, evidence collection and update process |
| Video and multimedia | Partial: video production plus upstream AI-video production workflow | Verified provider/tool adapters, FFmpeg execution, and actual end-to-end media generation remain unverified |
| Social publishing | Partial: general social media growth | Platform-specific analytics/publishing adapters and verified execution paths |

## Acquisition order

The MCP capability catalog is informational only. None of its candidates are installed or configured, and provider-specific MCP adapters remain unimplemented.

1. Search active, popular upstream repositories for permissively licensed, focused skills. Check licenses at the skill scope, pin immutable commits, preserve notices, inspect all supporting files, and document execution or billing risks.
2. Prefer high-coverage gaps that can be filled by upstream sources, including focused coding, testing, SEO, and cloud skills. Do not import a source with unclear redistribution rights (for example, the reviewed Vercel skills collection remains on hold pending a clear license file).
3. Create or improve an original skill only when a focused, useful skill is absent or upstream terms are unclear. Keep source links and licensing status visible, and do not make claims of runtime quality before representative verification.
4. Keep provider integrations and external APIs in separate adapters/capability metadata; do not put credentials or private configuration in this repository.
