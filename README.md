<div align="center">

# Tejeswar Reddy Narreddy (Eswar)
### Senior Full-Stack & Systems Engineer • 5+ Years Experience

[![Portfolio](https://img.shields.io/badge/Portfolio-eswar0108.github.io-6366F1?style=for-the-badge&logo=google-chrome&logoColor=white)](https://eswar0108.github.io)
[![GitHub](https://img.shields.io/badge/GitHub-Eswar0108-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Eswar0108)
[![Email](https://img.shields.io/badge/Contact-tejeswar3962@gmail.com-EC4899?style=for-the-badge&logo=gmail&logoColor=white)](mailto:tejeswar3962@gmail.com)

<p align="center">
  <i>Specializing in resilient backend architectures, high-throughput API gateways, event-driven pipelines, and high-performance web applications.</i>
</p>

</div>

---

### 💼 Engineering Overview

- **Track Record**: 5+ years designing, scaling, and maintaining enterprise web applications, real-time gateways, and cloud infrastructure.
- **Enterprise Codebases**: The vast majority of my commercial production code lives inside private organizational repositories and enterprise systems under non-disclosure agreements.
- **Architectural Tenets**: Zero-data-loss event streaming, fault tolerance (circuit breakers, exponential backoff with jitter), cryptographic security, and clean separation of concerns.

---

### 🌟 Flagship Open-Source Architecture

### 🪝 [RelayHook](https://github.com/Eswar0108/relayhook)
> **High-throughput, resilient webhook gateway, cryptographic signature verifier, and event delivery engine.**

- **Hard Systems Engineering**:
  - **Cryptographic Verification**: Timing-safe HMAC-SHA256 for Stripe (with replay timestamp window verification), GitHub, Shopify, and custom providers.
  - **Circuit Breaker Pattern**: Per-destination state machines (`CLOSED`, `OPEN`, `HALF_OPEN`) with automated recovery probes to protect downstream services from cascading collapse.
  - **Exponential Backoff with Full Jitter**: AWS-style backoff calculation to avoid thundering-herd retry storms, coupled with automated routing to a **Dead-Letter Queue (DLQ)**.
  - **Durable Ingestion**: Instant 202 Accepted response with non-blocking async execution.
  - **Observability**: Prometheus metrics exporter (`/metrics`), health probes, and a built-in dark-mode live replay dashboard.
- **DevOps**: Docker, Docker Compose, automated CI test matrix covering all security and circuit breaker state transitions.

---

### 🛠️ Core Competencies & Architecture Stack

| Domain | Technologies & Systems |
| :--- | :--- |
| **Backend & Systems Architecture** | Python (FastAPI, AsyncIO), Node.js, RESTful API Design, Microservices, Event-Driven Queues |
| **Resilience & Distributed Patterns** | Circuit Breaker, Exponential Backoff & Jitter, Idempotency Deduplication, Dead-Letter Queues |
| **Data & Storage** | PostgreSQL, Neon DB, SQLite (WAL Mode), Redis, Schema Migrations & Index Optimization |
| **Security & Auth** | Cryptographic Signatures (HMAC-SHA256), Timing Attack Prevention, Webhook Ingestion Guards |
| **Frontend & UI Systems** | TypeScript, React.js, Next.js, Tailwind CSS, Complex State Management, UI Latency Budgeting |
| **DevOps & Cloud** | Docker, Docker Compose, GitHub Actions CI/CD, Linux Systems, Vercel |

---

### 📈 GitHub Activity & Engineering Metrics

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=Eswar0108&show_icons=true&theme=tokyonight&hide_border=true" height="165" />
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=Eswar0108&theme=tokyonight&hide_border=true" height="165" />
</p>

---

<p align="center">
  <sub>Open to senior engineering roles, architectural consulting, and high-impact distributed systems collaborations.</sub>
</p>
