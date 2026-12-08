# AI_at_the_Edge - Idea Brief

| Field | Value |
|---|---|
| **Idea Owner** | Santanu Pathak [PM] |
| **Sponsor** | TBD [PM] |
| **Document Status** | First Draft [PM] |
| **Date** | 1st December 2026 [PM] |
| **Related Product/Program** | Akamai Inference Cloud (Oct 2025) and AI Grid (Mar 2026) (proposed) [W1][W2]; Akamai Functions (Spin/Wasm), Agent Sandbox (Tech Preview), Akamai Inference (Beta) and EdgeWorkers (proposed) [S1][S2][S4]. [PM] |
| **Target Customer Segment** | Enterprises serving AI globally in gaming, financial services, media and retail, plus AI-native developers. [M1][M10][W2] [PM] |

# Idea

## Idea Statement
Akamai's docs describe a layered stack: Functions (Wasm, Akamai Cloud regions) runs agent and application logic, the Agent Sandbox runs agent-generated code safely, and Akamai Inference (Beta) supplies models. The idea statement needs to say which layer it covers. (Inference, Weak) [S1][S3][S4]

**PM input:**
- **IDEA-1.1** *What is the idea in one or two sentences?* Enable Akamai's Edge platform to host VMs which can be used to deploy Functions and Akamai Inference at the edge having attached storage and custom local LLMs. [PM]
- **IDEA-1.2** *How would you describe it to a customer in plain words?* Akamai Functions and Inference is now at the Akamai Edge, giving vast scale, security and performance for customers using it. [PM]

## Differentiation
**Competitors.**
- Cloudflare is the nearest competitor. It offers an edge network, serverless GPU inference, an agent platform (Durable Objects, Sandboxes, Agents SDK) and public per-token pricing. Workers AI and AI Gateway were unified in Aug 2026. (Moderate; Strong for first-party recap) [M2][M6][W10]
- Fastly does not host inference. It competes on semantic caching, AI Firewall and cost control for third-party LLM calls. (Moderate) [M3][M8]; (Weak) [W7]
- AWS keeps edge AI to lightweight logic (Lambda@Edge) and heavy inference in the cloud core. GPU-capable edge (Local Zones, Wavelength) is separate. (Moderate) [M5]
- Google and Azure address sovereignty with on-prem and air-gapped stacks, not CDN-edge inference. (Weak) [M14][W15]

**Akamai today.**
- Akamai claims 4,400+ locations, request-level orchestration across edge, regional and core, semantic caching, Akamai Functions (Wasm), EdgeWorkers and Blackwell GPUs. No customers are named and no prices are published. The claims are first-party and unverified. (Strong as first-party claims; Moderate) [W1][W2][M1][M7]
- Akamai says centralized infrastructure remains best for training and frontier models, and the grid extends inference outward. (Strong) [W2]
- EdgeWorkers (V8, CDN pipeline, every edge node) is the "traffic controller". Functions (Wasm/Spin, Akamai Cloud regions) is the "application server" for logic, APIs and AI inference endpoints. The two are complementary. (Strong) [S2][S3]
- Functions inherits Akamai CDN, API Acceleration and App & API Protector integration, and can serve as a Property origin. It uses open standards (Spin, Wasmtime, WASI), with Rust, JavaScript/TypeScript, Python and Go production-grade. (Strong) [S1][S2][S7][S9]
- The Agent Sandbox claims instant-start Wasm isolation, global deployment and pay-per-invocation pricing against proprietary and container-heavy options. Network is deny-by-default. It works with any OpenAI-compatible model and integrates with Akamai Inference (Beta). The performance and price claims are unverified and unpriced. (Weak, vendor claims; Strong for OpenAI compatibility and the Inference integration) [S4]
- Constraint on the "edge inference" story: inference runs outside Functions, and Functions runs in 25+ regions, not on every CDN node. (Strong) [S3][S6]

**Possible differentiators (Inference, Weak).** Footprint scale, one provider across edge and core, built-in security and governance, and transparent pricing (only Cloudflare publishes prices). In-region CDN-edge inference could serve sovereignty buyers without customer-owned hardware; this needs validation. [M1][M2][M3][M12][M14]

**PM input:**
- **IDEA-2.2** *Why would we be the one to do it?* Akamai operates a massive global edge footprint spanning more than 4,350 locations across more than 130 countries with over 1,000 Tbps of network capacity, providing high-availability, low-latency routing and origin offload during peak global traffic events. Akamai is investing in building out a full-stack AI portfolio, starting with the NVIDIA stack behind the Akamai Inference Cloud, which was announced in October 2025 and includes a revamped developer experience, AI security and runtime protection, and edge-native containers. Recent innovations include Akamai Functions, an edge-ready WebAssembly (WASM) function platform as a service (fPaaS) built from its acquisition of Fermyon in December 2025, and AI-ready adaptive threat management in App & API Protector. [PM]

# Need

## Problem / Opportunity
**Market shift.**
- Inference spend passes training in 2026 and is distributed and latency-sensitive. (Moderate) [W4]
- Agentic tasks use 5–30x more tokens than a chat query, so cost per task rises even as per-token cost falls (Gartner: 1T-parameter inference more than 90% cheaper by 2030). (Moderate) [W3][W4]
- Edge AI use was about 10% of enterprises in 2025 and is forecast above two-thirds by 2029 (Gartner). The forecast covers edge broadly, not CDN edge. (Moderate) [W5]
- The edge AI market is about $30B (2026e), 21.7% CAGR, 51.8% hardware. The CDN-edge inference segment is unsized. (Moderate) [M4]; (Weak) [M13]

**Customer pain.**
- Buyers report peak latency misses (50%) and weak unit-economics visibility (77%; 88.4% in a different sample). These are Akamai surveys. (Weak) [M9]
- More than 40% say cloud AI spend exceeds projections (vendor-sponsored, n=203). (Moderate) [M12]
- Developers building AI app builders, code-execution tools and multi-tenant SaaS need to run agent-written code without human review. The Sandbox targets this need. (Moderate) [S4]
- EdgeWorkers is "intentionally constrained" (low CPU, memory, time). Heavier edge logic (relational data, API orchestration, SSR, media processing) has no CDN-adjacent home, and Functions fills that gap. (Strong) [S2][S3]

**Agent traffic and control.**
- Agent and bot traffic is growing (DataDome: +41.5% QoQ to about 25B requests; 99.3% of sampled Muse requests came from cloud and CDN infrastructure). This creates a need for agent identity and policy at the CDN layer. (Moderate) [W6]
- Agentic traffic is cited as a growth driver by Cloudflare management (Moderate) [M10] and Fastly (Weak) [M3].
- Caution: "bots exceed humans" covers all automation. AI-specific requests were about 1.7% of DataDome customer traffic. (Moderate) [W6]; (Weak) [W18]
- Opportunity framing: the edge as a control and cost layer (caching, routing, token budgets, AI firewall) as well as a place to run models. (Weak) [W2][W7][W10]
- Only 29% of CISOs report comprehensive agent controls (vendor survey). (Weak) [W8]
- Illustrative control-plane example: a Function exposes token revocation as an OpenAPI interface and as an MCP server for agent control. (Weak) [S3]

> ⚠️ **Needs PM input:** NEED-1.2, NEED-1.3 (no sourced frequency or quantified cost per customer; survey figures above are Weak and vendor-run) (see reports/AI_at_the_Edge_idea_status.html)

## Target Customer
**First segments (evidence-based).**
- Akamai's stated verticals are gaming (NPCs, sub-50 ms inference), financial services (personalization, fraud), media (transcoding, dubbing), retail (in-store AI) and physical AI. No customers are named. (Moderate) [M1][W1][W2]
- Developers and AI-native companies lead Cloudflare's segment (an AI company signed an $11M one-year Workers contract). (Moderate) [M10]
- Functions users are developers who build with Spin and deploy with `spin aka deploy`. Sandbox targets AI app builders, code-execution tools and multi-tenant SaaS. (Strong) [S1][S4]
- A $200M, four-year multi-thousand-GPU agreement shows at least one large buyer of dedicated capacity (unnamed). (Moderate) [M1][W2]
- Docs list only illustrative verticals (retail APIs and sessions, financial data, media and news SSR, digital assets, SaaS, streaming). (Weak) [S3]

**Other signals.**
- Regulated, sovereignty-driven buyers (government, finance, healthcare) are the target of Google and Azure on-prem stacks. Buyers with residency pressure, notably in Europe, care where inference runs. (Weak) [M14][W5][W19]
- Organizations scaling AI globally are most likely to need sub-250 ms (80% vs 48.8% of API-first). (Weak) [M9]
- Developers prefer API-level access to GPU rental. Production teams move to dedicated hosts when catalog or latency limits bite. (Weak) [W11][W12]

**Buying criteria and decision role.**
- Top buying criteria in a vendor survey are privacy and sovereignty (53%), latency (43%) and TCO (40%). Sources disagree on the ranking (privacy first in [M12], latency first in [M16]). (Moderate) [M12]
- Team accounts carry contract-defined limits, and custom limits come via an Akamai representative. This suggests a sales-assisted enterprise motion. Personal accounts are for experimentation. (Moderate) [S5][S6]

**PM input:**
- **NEED-2.2** *What role makes the buying and the using decision?* CIO, CTOs like profiles are the key enterprise buying roles. [PM]

# Proof

## Hypotheses
Candidate hypotheses (inference from the docs, not PM-confirmed; the docs offer no data for either) [S4][S5]:
- **H1 (hypothesis).** Agent builders will pay for Wasm-isolated execution if start time and price beat container sandboxes.
- **H2 (hypothesis).** Functions-hosted agent logic plus Akamai Inference (Beta) can meet a latency target the PM sets.

**PM input:**
- **PROOF-1.1** *What must be true for this idea to work?* Agent builders will pay for Wasm-isolated execution if start time and price beat container sandboxes. [PM]
- **PROOF-1.2** *Which assumptions about the customer, the value and the feasibility are the riskiest?* Functions-hosted agent logic plus Akamai Inference (Beta) can meet a latency target the PM sets. [PM]

## Early Evidence
**What exists today (the evidence is thin).**
- Akamai launched Inference Cloud (Oct 2025, 20 initial GPU locations) and AI Grid (Mar 2026). The $200M cluster agreement is the only disclosed commercial proof. There are no quantified latency or cost results, named customers or pricing. (Strong that the evidence is thin) [W1][W2]; (Moderate) [M1]
- Gaming "sub-50 ms inference" is Akamai's only quantified latency claim for inference. (Weak) [W2]
- Product maturity: Sandbox Tech Preview, Cron Tech Preview, KV Limited availability, Akamai Inference Beta (Sandbox page updated 2026-11-20). (Strong) [S1][S4][S5]
- Documented Functions limits: Standard tier 20 MiB memory, 500 ms CPU, 15 s wall time; Extended 128 MiB, 1000 ms, 30 s. Sandbox supports steps of about one minute. Functions runs in "more than 25" regions (no list). (Strong) [S4][S5]; (Moderate) [S6]
- No Functions latency percentiles, cold-start figures, adoption counts or pricing appear in the nine docs. The only latency figure is an illustrative "under 50 ms" session-validation example. (Strong as absence; Weak for the example) [S3][S6]
- Gap: no independent customer proof of paid CDN-edge inference adoption. No named customer case was found in any research run. (Strong as absence) [W2][S3]

**Competitor and market signals.**
- Cloudflare Q3 2026: revenue $782.5M (+39%), raised guidance, agentic workloads cited, inference revenue undisclosed. (Moderate) [M10]
- Fastly Q4 2025 revenue $172.6M (+23%), with market enthusiasm tied to agent-governance launches. (Weak) [W17][W7]
- Pricing reference: Cloudflare Llama 3.1 8B FP8 Fast at $0.045 in / $0.384 out per million tokens. Rates can change quickly (one model +140% from Dec 1, 2026). (Strong) [M2]; (Weak) [W12]
- Developer evidence of edge inference limits: variable first-token latency, limited catalog, no published p50/p95. (Weak) [W14][W12]
- Demand surveys: Akamai n=200 (x2), Cloudian n=203, Google/Omdia (n unconfirmed). All are vendor-linked. (Weak) [M9][M11][M12]

## Risks & Unknowns
**Market and commercial.**
- Hardware-heavy definitions inflate "edge AI" size. The CDN-edge inference segment is likely much smaller and unsized. (Moderate) [M4]; (Weak) [M13]
- Frontier and large models stay centralized, which caps the edge-inference share. (Strong) [W2]; (Moderate) [M1]
- Cloudflare leads developer mindshare and the platform bundle. Fastly offers control without GPU capex. Hyperscalers hold enterprise on-prem and telco edge. (Moderate) [M6][M10]; (Weak) [W7][W15]
- Semantic caching and gateways can cut cloud LLM costs without edge GPUs, reducing the need for edge inference. (Weak) [M3]
- Many enterprise use cases tolerate 250-500 ms, and sub-millisecond edge AI may not pay back in ROI. (Weak) [M9][M16]
- Vendor-sourced demand data (Akamai, Fastly, Cloudflare, Cloudian) may overstate demand. (Weak) [M3][M9][M12]
- Capacity and price risk: few GPUs per POP at distributed sites, per-model price volatility and complex usage billing. (Weak) [W12][W14]

**Technical and product.**
- Maturity risk: preview and beta labels, no GA date or pricing, and undated plans (microVM, long-running stateful Sandbox components). (Strong) [S4][S6]
- Resource ceilings: 20-128 MiB memory, 128 MiB bundle cap and 20 deploys per account per hour (not increasable) rule out hosting models in Functions. Scale limits: 50 functions per account, 10,000 subrequests per minute per Function, KV 50 writes/s, no managed PostgreSQL or Redis yet. (Strong) [S2][S5]
- Footprint gap: Functions runs in 25+ Akamai Cloud regions while EdgeWorkers and AI Grid cite thousands of locations. Only the HTTP trigger is supported, and Cron jobs are not guaranteed on time. (Strong) [S2][S5][S6][S8]
- Documentation inconsistencies on inference placement and default wall time need resolving before the idea relies on either. (Moderate) [S2][S3][S5]

**Security, legal and sovereignty.**
- Silent cloud fallback can break edge sovereignty, and resource exhaustion could induce it. (Moderate) [W9]
- Agent identity spoofing and undeclared agentic browsers evade crawler-name controls (spoofing +45% Feb-Jul 2026). (Moderate) [W6]; (Weak) [W22]
- Prompt injection and data leakage are the top agent risks. MCP and supply-chain incidents were reported in 2026, but only by aggregators. (Weak) [W8][W16]

**Conflicts in the sources (flagged in context §5).**
- Inference on Functions: [S2] lists "AI inference" and "AI inference endpoints" as Functions workloads, while [S3] says "inference itself runs outside of functions". The working reading (inference) is that Functions hosts the endpoint and calling logic, not the model. The same tension applies to the "Akamai Functions" claim in [W2]. This needs PM or Akamai confirmation.
- Wall time: [S2] says "30 seconds default, extendable" while [S5] gives Standard 15 s and Extended 30 s. This is likely a tier-naming difference. [S5] (the Quotas page) governs until confirmed.
- Footprint: Functions runs in 25+ Akamai Cloud regions [S6], EdgeWorkers on all edge locations [S2], and AI Grid cites 4,400+ locations [W2][M1]. These are different layers, and "edge" for Functions means cloud regions. Any "CDN-edge inference" positioning must say which layer.
- Limits: [S4] says Sandbox CPU and memory limits exist but gives no values, and [S5] gives Functions limits only.
- Buying criteria and demand: privacy/sovereignty first (Cloudian 53%) vs latency first (blog framework) [M12][M16]. Sub-250 ms need is 64% vs 80% (different Akamai samples) [M9]. Cloudflare pricing from third parties conflicts, and the first-party table [M2] governs over [W12][M16]. "Edge AI" in analyst forecasts means devices and sites, whereas Akamai means CDN-edge GPUs [W5][W2]. Bot share is 57.5% automated vs about 1.7% AI-specific [W18][W6].

**Unknowns that would change the decision.**
- Named, quantified customer case for CDN-edge inference, and which workloads run at the edge today at what volume. [M1][W2][S3]
- Sizing of CDN/edge-network inference as a segment. [M4][M13]
- Published latency percentiles (p50/p95 time-to-first-token) and measured cost per token for Akamai, Cloudflare or Fastly. [W12][W14]
- Akamai pricing and packaging for Functions, Sandbox and Inference (Beta). [S6][M2]
- What Akamai Inference (Beta) is: models, GPU locations, APIs, pricing, eligibility. [S4]
- How Functions, Sandbox, Inference Cloud and AI Grid fit as one architecture. [S1][S4][W2]
- GA status and cold-start figures for Functions and Sandbox. [S6]
- Whether the Standard tier (20 MiB, 500 ms CPU) is enough for the targeted agent and orchestration logic; Sandbox CPU and memory values are unstated. [S4][S5]
- Which Functions regions exist and whether they meet in-region and sovereignty needs. [S6]
- Which regulations require in-region inference, and whether buyers treat CDN edge as meeting them. [W19]
- Which agentic use cases need the edge rather than centralized orchestration; current evidence is vendor material. [M6]
- AWS, Google and Azure edge pricing and GPU availability were not collected. [M5][M14]
- Primary sources not read: Akamai surveys, Google/Omdia PDF, Gartner releases (403), HUMAN Security (403), Fastly releases. [M9][M11][W3][W18]
- Not covered: Akamai vs Cloudflare benchmarks, per-vendor security and compliance features, and other competitors (Vercel, Netlify, Fly.io, Lumen, Equinix, telco edge).

# Next

## Next Experiments
Candidate experiment (inference, Weak, not PM-confirmed): deploy a sample agent to the Sandbox with an OpenAI-compatible model and Akamai Inference (Beta) to measure end-to-end latency and step duration against the Standard and Extended tiers. In parallel, ask the account team for Sandbox limits, Inference (Beta) terms and pricing. [S4][S5]

**PM input:**
- **NEXT-1.1** *What is the cheapest next step to test the riskiest hypothesis?* Candidate experiment 1: Deploy a VM on few Edge servers and install Akamai Functions on them. Have internal Akamai Functions based applications use them to measure end-to-end latency, performance and related security. [PM]
  Candidate experiment 2: deploy a sample agent to the Sandbox with an OpenAI-compatible model and Akamai Inference (Beta) to measure end-to-end latency and step duration against the Standard and Extended tiers. In parallel, compare the current Sandbox limits, Inference (Beta) terms and pricing. [S4][S5]
- **NEXT-1.2** *Who does it, by when, and what result would change the decision?* Potential built Teams: Edge Servers, Akamai Functions, STG, Mapper [PM]

## Recommendation
The docs support only a "validate before committing" stance, because key products are in preview or beta. This is not a pursue/park/kill decision. (Weak) [S4]

**PM input:**
- **NEXT-2.1** *Pursue, park or kill?* Pursue [PM]

> ⚠️ **Needs PM input:** NEXT-2.2 (pursue, park or kill, with reasoning and what would change it) (see reports/AI_at_the_Edge_idea_status.html)

---
## Drafting notes (remove before sharing)
- Context used: v3 · Stage: Idea (Snapshot has no stage; type default used) · Generated: 2026-12-08
- Answered 7 · Partial 9 · Unanswered 9 (required-for-stage counts; all 25 questions are required)
- Related Product/Program and Target Customer Segment are "proposed" Snapshot values, not PM-confirmed.
