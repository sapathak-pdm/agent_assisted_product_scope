# References Research: AI_at_the_Edge
_Version: v1 · 2026-12-03 · Previous: none · Added: 9 sources · Focus: "Akamai Functions, EdgeWorkers comparison, limits, Agent Sandbox (Tech Preview), Akamai Inference (Beta)"_

All nine sources are first-party Akamai TechDocs pages (read as data). Evidence strength reflects that they are first-party and current, but they are product documentation, not customer or performance evidence.

## 1. Executive summary
- Akamai Functions is a serverless PaaS on WebAssembly (Spin/Wasmtime) that runs in Akamai Cloud regions ("more than 25 regions"), not in the CDN pipeline on every edge node. [S1][S6]
- It complements EdgeWorkers (JavaScript/V8 in the CDN, thousands of locations). EdgeWorkers governs how traffic flows. Functions governs what happens to data (business logic, APIs, AI inference endpoints). [S2]
- The docs conflict on inference. The comparison page lists "AI inference" as a Functions use. The use-cases page says AI agents can call inference but "inference itself runs outside of functions". [S2][S3]
- Hard limits make Functions unsuitable for hosting models. Standard tier is 20 MiB memory, 500 ms CPU and 15 s wall time. Extended is 128 MiB, 1000 ms and 30 s. Bundle size is capped at 128 MiB. [S5]
- Agent Sandbox (Tech Preview, page updated 2026-11-20) runs agent-generated JS/TS/Python in a deny-by-default Wasm sandbox on Functions, and "integrates directly" with Akamai Inference (Beta). The docs give no details on Inference (models, APIs, limits, pricing). [S4]
- Functions pricing, GA status, cold-start numbers and customers are not in these pages. [S6]

## 2. Problem signals
- Origin compute is the problem Functions targets: offload origin compute without CDN execution-model limits. Examples are API calls served from the nearest region, SSR leaving the origin with data APIs only, and session validation under 50 ms. — *Moderate* [S3]
- EdgeWorkers is "intentionally constrained" (low CPU, memory and time) so heavy workloads cannot cause contention in small CDN regions. This leaves a gap for heavier edge logic, which Functions fills. — *Strong* [S2]
- Agent-generated code that runs without human review needs strong isolation. The Sandbox is aimed at AI app builders, code-execution tools and multi-tenant SaaS. — *Moderate* [S4]

## 3. Customer / user evidence
- Use-case examples are illustrative scenarios (a retailer, a financial data provider, a news platform, a SaaS, a streaming provider), not named customers. — *Strong* (that no customers are named) [S3]
- No customer counts, adoption data or case studies appear in any of the nine pages. — *Strong* (absence) [S1][S3][S6]
- Intended users are developers who build with Spin and deploy with `spin aka deploy`. Personal accounts are for experimentation. Team accounts are for production and carry contract-defined limits. — *Strong* [S1][S6]

## 4. Market & competitor notes (internal)
- Akamai positions the Sandbox against "proprietary or container-heavy options" on three claims: instant-start Wasm isolation, global deployment across Akamai Cloud regions, and pay-per-invocation pricing. No prices or named competitors are given. — *Weak* (vendor claims) [S4]
- Akamai describes Functions as "a globally distributed PaaS" with geo-replication on by default and routing to the fastest responding region. — *Moderate* [S1]
- Inference: the 25+ regions of Functions differ from the 4,400+ locations cited in the AI Grid material (context §2). "Edge" for Functions means Akamai Cloud regions, which affects any "CDN-edge inference" positioning. Needs PM confirmation. — *Weak* [S2][S6]

## 5. Technical constraints & dependencies
- **Runtime and layer.** Functions uses WebAssembly (Spin) in Akamai Cloud regions. EdgeWorkers uses JavaScript (V8) in the CDN/HTTP pipeline. — *Strong* [S2]
- **Triggers.** Only the `http` trigger is supported for Spin apps now (`[[trigger.http]]` with `route` and `component`). Cron is Tech Preview. Key-Value store is Limited availability. — *Strong* [S1][S8][S5]
- **Inference placement.** "Inference itself runs outside of functions." The Sandbox works with any OpenAI-compatible model via standard APIs, and it integrates with Akamai Inference (Beta). — *Strong* [S3][S4]
- **Sandbox maturity.** Tech Preview. It supports intermittent agents completing steps in about one minute. Long-running stateful components and microVM support are planned, with no dates. Needs Spin CLI 4.0.0+, Rust with `wasm32-wasip2`, Node.js, Python 3.12, `wac` 0.12.0+ and `wasm-tools` 1.246.1+. — *Strong* [S4]
- **Sandbox isolation.** Network is deny-by-default. CPU and memory have hard limits (values not given). Risky APIs are removed. — *Strong* [S4]
- **Data access.** Functions can make outbound HTTP calls to any hostname. It has Functions KV and customer-managed MySQL, PostgreSQL and Redis. MySQL is compatible with Linode DBaaS (single-region). PostgreSQL is not yet compatible with Linode DBaaS. Akamai has no managed Redis (the Quotas page mentions Akamai ValKey as an alternative). Managed PostgreSQL and Redis are on the roadmap. — *Strong* [S2][S5]
- **Languages.** The matrix recommends Rust, JavaScript/TypeScript, Python and Go for production. Full Spin SDK support: JavaScript, Python, C#/.NET, TypeScript, Go, Rust (and Prolog). Java, Swift, Scala (JVM) and Kotlin (JVM) are "in progress" for the Spin SDK. Spin needs WASI support. — *Strong* [S7]
- **Edge integration.** Functions can be the origin for an Akamai Property (Origin Server type "Functions", plus Modify Outgoing Request Path). Staging activation is recommended. EdgeWorkers can call Functions, and Functions can write to EdgeKV admin APIs. — *Strong* [S9][S3]
- **Security integration.** Because it runs inside Akamai Cloud, Functions can work with API Acceleration, App & API Protector and Akamai managed databases. — *Moderate* [S1]
- **Identity.** Akamai Control Center is the identity provider (Control Center or GitHub credentials for `spin aka login`). — *Strong* [S6][S9]
- **Inter-function calls.** Calling one Function from another through its public URL adds CDN round-trip latency. Use local service chaining. — *Strong* [S5]

## 6. Metrics & data points
| Metric | Value | Source | Strength |
|---|---|---|---|
| Regions | "more than 25" | [S6] | Moderate (no list) |
| CPU time (Standard / Extended) | 500 ms / 1000 ms | [S5] | Strong |
| Memory (Standard / Extended) | 20 MiB / 128 MiB | [S5] | Strong |
| Wall time (Standard / Extended) | 15 s / 30 s | [S5] | Strong |
| EdgeWorkers execution time | under 10 s (varies by event and tier) | [S2] | Strong |
| Functions default execution time | 30 s default, extendable (differs from the Standard 15 s in [S5]) | [S2][S5] | Strong (conflict, see §8) |
| Request / response body | 10 MiB each (caps do not apply when streaming) | [S5] | Strong |
| Headers | 64 count, 32 KiB total, each direction | [S5] | Strong |
| Outbound subrequests | 10,000 per minute per deployed Function | [S5] | Strong |
| Request rate cap | none explicit; load testing needs the Account team | [S5] | Strong |
| Bundle size | 128 MiB (cannot be increased) | [S5] | Strong |
| Functions per account | 50 | [S5] | Strong |
| Deploys per account per hour | 20 (cannot be increased) | [S5] | Strong |
| Application variables | 1024 bytes each, 4096 bytes combined | [S5] | Strong |
| KV store | 1000 reads/s, 50 writes/s per Function; 1 KiB key and value | [S5] | Strong |
| Cron | 10 per account; not guaranteed to run on time | [S5] | Strong |
| Logs | 1 MiB per line, 10 MiB per invocation, 60-day retrieval | [S5] | Strong |
| `spin aka` plugin | 50 API calls/min per user; PATs max 100, 90-day life; login 15 days | [S5][S6] | Strong |
| Sandbox step duration | about one minute (intermittent agents) | [S4] | Moderate |
| Session-validation latency example | under 50 ms (Redis co-located, illustrative) | [S3] | Weak |

Custom values for CPU, memory, wall time and request limits are possible through an Akamai representative. [S5]

## 7. Decisions & non-goals (as stated by the docs)
- Do not choose between EdgeWorkers and Functions. Use each at its layer. EdgeWorkers is the "traffic controller". Functions is the "application server". — *Strong* [S2][S3]
- Functions is not the inference host. Inference runs elsewhere (Akamai Inference or any OpenAI-compatible endpoint). — *Strong* [S3][S4]
- Not stated and not committed: GA date for Functions or the Sandbox, dates for microVM and long-running support, Inference (Beta) scope. — *Strong* (absence) [S4][S6]

## 8. Conflicts
- **Inference on Functions.** [S2] lists "AI inference" and "AI inference endpoints" as Functions workloads. [S3] says "inference itself runs outside of functions". Reading: Functions hosts the endpoint and logic that calls an inference backend, not the model.
- **Wall time.** [S2] says "30 seconds default, extendable". [S5] says Standard is 15 s and Extended is 30 s. Likely a tier-naming difference, so confirm which tier is default.
- **Scale of "edge".** Functions runs in 25+ Akamai Cloud regions [S6]. EdgeWorkers runs on all edge locations [S2]. Context material cites 4,400+ locations for AI Grid. These are different layers.
- **Limit values.** [S4] says Sandbox CPU and memory limits exist but gives no values. [S5] gives Functions limits only.

## 9. Open questions & gaps
1. What exactly is Akamai Inference (Beta): models, GPU locations, APIs, pricing, eligibility? The Sandbox page only links to it. [S4] Matters for IDEA-2 and PROOF-2.
2. How do Functions, Sandbox, Inference Cloud and AI Grid fit as one architecture? The docs do not say.
3. Are Functions and Sandbox GA? What is the pricing model and what are cold-start figures? [S6] has none.
4. Is a 20 MiB memory and 500 ms CPU Standard tier enough for the agent and orchestration logic the idea targets? Sandbox limits are unstated. [S4][S5]
5. Which Functions regions exist, and do they meet in-region and sovereignty needs? [S6]
6. Any customer deployments or measured latency for Functions? None in these pages. [S3]

## 10. Source index
| Tag | Title | Type | Location | Date | Notes |
|---|---|---|---|---|---|
| S1 | Akamai Functions: Welcome | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/welcome | "Updated 14 days ago" at fetch (about mid-Nov 2026) | Overview, features, doc structure, preview labels |
| S2 | Akamai Functions and EdgeWorkers Comparison | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/akamai-functions-and-edgeworkers-comparison | Not shown | Comparison table, data stores |
| S3 | Akamai Functions and EdgeWorkers Use Cases | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/use-cases | 2026-08-19 | Illustrative scenarios; inference caveat |
| S4 | Akamai Agent Sandbox (Tech Preview) | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/akamai-agent-sandbox-tech-preview | 2026-11-20 | Sandbox; Inference (Beta) mention only |
| S5 | Quotas and Limits | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/quotas-and-limits | Not shown | All numeric limits |
| S6 | FAQ | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/faq | Not shown | Regions, accounts; silent on pricing, GA, cold starts |
| S7 | WebAssembly Language Support Matrix | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/webassembly-language-support-matrix | Not shown | Language/WASI/Spin SDK matrix |
| S8 | HTTP Trigger Reference | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/http-trigger-reference | 2026-10-08 | Only the http trigger; Spin headers |
| S9 | Integrate with Property Manager | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/integrate-with-property-manager | Not shown | Origin type "Functions" tutorial |

## 11. Findings by document section
### IDEA-1 Idea Statement
- Proposal (Inference): Akamai's own docs describe a stack where Functions (Wasm, Akamai Cloud regions) runs agent and application logic, the Agent Sandbox runs agent-generated code safely, and Akamai Inference (Beta) supplies models. The idea statement should state which layer it covers. — *Weak* [S1][S3][S4]

### IDEA-2 Differentiation
- Functions and EdgeWorkers are complementary layers. EdgeWorkers (V8, CDN pipeline, every edge node) handles traffic logic. Functions (Wasm/Spin, Akamai Cloud regions) handles application logic, APIs and AI inference endpoints. — *Strong* [S2]
- The Agent Sandbox claims instant-start Wasm isolation, global Akamai Cloud deployment and pay-per-invocation pricing against proprietary and container-heavy options. Deny-by-default network and removal of risky APIs limit the blast radius of agent-generated code. Claims are unverified and unpriced. — *Weak* (vendor claims) [S4]
- Functions inherits Akamai CDN, API Acceleration and App & API Protector integration, and can serve as a Property origin ("Functions" origin type). — *Strong* [S1][S9]
- Open standards base: Spin, Wasmtime and WASI. Rust, JavaScript/TypeScript, Python and Go are the production-grade languages. — *Strong* [S2][S7]
- The Sandbox works with any OpenAI-compatible model and integrates with Akamai Inference (Beta). — *Strong* [S4]
- Constraint on the "edge inference" story: inference runs outside Functions, and Functions runs in 25+ regions, not on every CDN node. — *Strong* [S3][S6]

### NEED-1 Problem / Opportunity
- Developers building AI app builders, code-execution tools and multi-tenant SaaS need to run agent-written code without human review. The Sandbox targets this need. — *Moderate* [S4]
- EdgeWorkers' deliberately low limits leave heavier edge logic (relational data, API orchestration, SSR, media processing) without a CDN-adjacent home. Functions fills that gap. — *Strong* [S2][S3]
- Control-plane example: a Function exposes a token-revocation API as an OpenAPI interface and as an MCP server for AI agent control. — *Weak* (illustrative scenario) [S3]

### NEED-2 Target Customer
- Primary users are developers who use Spin and `spin aka`. Sandbox targets AI app builders, code-execution tools and multi-tenant SaaS. — *Strong* [S1][S4]
- Illustrative verticals: retail (APIs, sessions), financial data, media and news (SSR), digital assets (image processing), SaaS, streaming. No named customers. — *Weak* [S3]
- Enterprise accounts: team accounts get contract-defined limits, and custom limits come via an Akamai representative, which suggests a sales-assisted motion. — *Moderate* [S5][S6]

### PROOF-1 Hypotheses
- Candidate hypotheses to test (Inference): (a) agent builders will pay for Wasm-isolated execution if start time and price beat container sandboxes; (b) Functions-hosted agent logic plus Akamai Inference (Beta) can meet a latency target the PM sets. Docs offer no data for either. — *Weak* [S4][S5]

### PROOF-2 Early Evidence
- Maturity today: Sandbox is Tech Preview, Cron is Tech Preview, KV is Limited availability, and Akamai Inference is Beta (page updated 2026-11-20). — *Strong* [S1][S4][S5]
- Documented performance: Standard tier 20 MiB memory, 500 ms CPU, 15 s wall time. Extended tier 128 MiB, 1000 ms, 30 s. Sandbox supports steps of about one minute. — *Strong* [S4][S5]
- No latency percentiles, cold-start figures, customer names, adoption counts or pricing appear in any page. The only latency figure is an illustrative "under 50 ms" session-validation example. — *Strong* (absence) / *Weak* (example) [S3][S6]
- Presence in "more than 25 regions". — *Moderate* [S6]

### PROOF-3 Risks & Unknowns
- Maturity risk: preview and beta labels, no GA or pricing, planned features (microVM, long-running stateful components) undated. — *Strong* [S4][S6]
- Resource ceilings: 20-128 MiB memory, bundle cap of 128 MiB and 20 deploys per account per hour (not increasable) limit in-function model or heavy workloads. — *Strong* [S5]
- Scale limits: 50 functions per account, 10,000 subrequests per minute per Function, KV 50 writes/s, no managed PostgreSQL or Redis yet. — *Strong* [S2][S5]
- Cron jobs are not guaranteed to run on schedule. — *Strong* [S5]
- Documentation inconsistency on inference and wall-time defaults needs resolution before the idea relies on either (see §8). — *Moderate* [S2][S3][S5]
- Geographic footprint differs between Functions (25+ regions) and CDN edge (thousands of locations). — *Strong* [S2][S6]
- Only the HTTP trigger is supported, which narrows event-driven agent patterns. — *Strong* [S8]

### NEXT-1 Next Experiments
- Candidate experiments (Inference): deploy a sample agent to the Sandbox with an OpenAI-compatible model and Akamai Inference (Beta) to measure end-to-end latency and step duration against the Standard and Extended tiers; ask the account team for Sandbox limits, Inference (Beta) terms and pricing. — *Weak* [S4][S5]

### NEXT-2 Recommendation
- No evidence yet. The docs support a "validate before committing" stance only because the key products are in preview or beta. — *Weak* [S4]

### Snapshot proposals
- Related product / program: Akamai Functions (Spin/Wasm), Akamai Agent Sandbox (Tech Preview), Akamai Inference (Beta), EdgeWorkers [S1][S2][S4] (proposal)
- Known constraints: inference runs outside Functions; Tech Preview/Beta status; Standard tier 20 MiB memory, 500 ms CPU [S3][S4][S5] (proposal)
