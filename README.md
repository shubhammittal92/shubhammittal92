<h1 align="center">Hi, I'm Shubham 👋</h1>

<p align="center">
  <b>Software Development Engineer @ Amazon</b> · Full-stack (React / TypeScript) + backend (Java, AWS) · JIIT CS '25
</p>

<p align="center">
  🏆 <b>LeetCode Knight</b> — rating 1928 (top 3.87%), 1,100+ problems solved · <b>CodeChef</b> max 1612
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/shubham-mittal-ab165321b/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://leetcode.com/"><img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode"/></a>
</p>

---

I build full-stack product features and ship fixes to open-source projects I actually use. My day job is frontend + backend on a production AI assistant platform; my nights are finding real bugs in live codebases, writing the regression test first, and getting the fix merged.

### 🛠️ Tech

![Java](https://img.shields.io/badge/Java-007396?style=for-the-badge&logo=openjdk&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white)
<br/>
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![Express](https://img.shields.io/badge/Express-000000?style=for-the-badge&logo=express&logoColor=white)
![Fastify](https://img.shields.io/badge/Fastify-000000?style=for-the-badge&logo=fastify&logoColor=white)
![Prisma](https://img.shields.io/badge/Prisma-2D3748?style=for-the-badge&logo=prisma&logoColor=white)
<br/>
![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![DynamoDB](https://img.shields.io/badge/DynamoDB-4053D6?style=for-the-badge&logo=amazondynamodb&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
<br/>
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-000000?style=for-the-badge&logo=anthropic&logoColor=white)
![Amazon Bedrock](https://img.shields.io/badge/Amazon%20Bedrock-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![RAG](https://img.shields.io/badge/RAG-5A45FF?style=for-the-badge&logo=databricks&logoColor=white)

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

### 📊 GitHub

<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=shubhammittal92&show_icons=true&count_private=true&include_all_commits=true&theme=tokyonight&hide_border=true" alt="GitHub stats"/>
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=shubhammittal92&layout=compact&theme=tokyonight&hide_border=true&hide=python,html,css&langs_count=6" alt="Top languages"/>
</p>

---

<p align="center">
  <a href="https://www.linkedin.com/in/shubham-mittal-ab165321b/">LinkedIn</a> · based in India
</p>
