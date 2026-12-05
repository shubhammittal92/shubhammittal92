# Hi, I'm Shubham 👋

**Software Development Engineer @ Amazon** · Full-stack (React / TypeScript) + backend (Java, AWS) · JIIT CS '25

I build full-stack product features and ship fixes to open-source projects I actually use. My day job is frontend + backend on a production AI assistant platform; my nights are finding real bugs in live codebases, writing the regression test first, and getting the fix merged.

🏆 **LeetCode Knight** — rating 1928 (top 3.87%), 1,100+ problems solved · **CodeChef** max 1612

---

### 💼 What I do at Amazon

- Work on a **full-stack self-service engineering platform** (React + TypeScript frontend, Java REST APIs on AWS) that lets teams onboard tools and skills to a production AI assistant. I own the **config-management interfaces** (version history, side-by-side diff review, one-click environment promotion) and a **parallel onboarding-workflow engine**.
- Designed a **Redis (ElastiCache) response caching layer** for an LLM service — cut repeat-query latency from ~8–12s to ~1–2s, serving ~17% of traffic from cache with event-driven invalidation.
- Root-caused a **90+ day latent production defect** (content-type mismatch across four service layers), eliminating ~1,500 customer-facing crashes a month.
- Built a **JSON Schema config-validation service** (AWS IAM + SigV4-signed requests) that blocks invalid config before code review.

---

### 🚀 Open-source contributions

Bugs I found, fixed, and got merged (or have open) in actively-maintained projects:

| Project | PR | What it fixed |
|---|---|---|
| **oscarbol09/jvm-mcp** | [#364](https://github.com/oscarbol09/jvm-mcp/pull/364) ✅ | Accept commas in JDBC URL query parameters |
| **oscarbol09/jvm-mcp** | [#317](https://github.com/oscarbol09/jvm-mcp/pull/317) ✅ | Fix Postgres URL scheme + malformed-URL handling |
| **oscarbol09/jvm-mcp** | [#291](https://github.com/oscarbol09/jvm-mcp/pull/291) ✅ | Honor `PGDATABASE` in the pg CLI + MCP handler |
| **oscarbol09/jvm-mcp** | [#288](https://github.com/oscarbol09/jvm-mcp/pull/288) ✅ | Infer Java version for macOS / SDKMAN / asdf layouts |
| **oscarbol09/jvm-mcp** | [#287](https://github.com/oscarbol09/jvm-mcp/pull/287) ✅ | Handle missing `jdk.attach` module without crashing |
| **payloadcms/payload** | [#20038](https://github.com/payloadcms/payload/pull/20038) | Return 403 instead of 500 when a session is revoked mid-refresh |
| **wanasit/chrono** | [#708](https://github.com/wanasit/chrono/pull/708) | Parse "day after tomorrow" / "day before yesterday" correctly |
| **apache/incubator-xtable** | [#1058](https://github.com/apache/incubator-xtable/pull/1058) | Convert Paimon partition values to typed values during sync |

---

### 📦 Projects

- **[bill-reminder](https://github.com/shubhammittal92/bill-reminder)** — Track recurring bills and subscriptions, get reminded before renewals. React/TS + Node/Express + SQLite, with a tested reminder engine and consolidated email digests via AWS SES. Multi-user with per-user data isolation.
- **[padosipro-fullstack](https://github.com/shubhammittal92/padosipro-fullstack)** — Full-stack app: Fastify + Prisma backend with email-OTP auth, paired with an Expo / React Native mobile client.

---

### 🔧 Tech

**Languages:** Java · C++ · C · TypeScript / JavaScript · SQL
**Frontend:** React · TypeScript · HTML5 · CSS3 · reusable component systems
**Backend:** REST APIs · Node.js · Express · Fastify · Prisma · microservices · OOP & design patterns
**Cloud & data:** AWS (Lambda, API Gateway, Step Functions, Fargate, S3, IAM, CloudWatch) · DynamoDB · Redis (ElastiCache) · PostgreSQL · MongoDB
**AI / GenAI:** Amazon Bedrock · LLM applications · RAG · MCP (Model Context Protocol) · tool calling
**Testing & tooling:** Vitest · unit & integration testing · CI/CD · Git

---

### 📫 Reach me

[LinkedIn](https://www.linkedin.com/in/shubham-mittal-ab165321b/) · [LeetCode](https://leetcode.com/) · based in India
