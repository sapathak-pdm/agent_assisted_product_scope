# AI_at_the_Edge - Idea Brief

| Field | Value |
|---|---|
| **Idea Owner** | Santanu Pathak [PM] |
| **Sponsor** | |
| **Document Status** | First Draft [PM] |
| **Date** | 1st December 2026 [PM] |
| **Related Product/Program** | Akamai Inference Cloud (Oct 2025) and AI Grid (Mar 2026) (proposed) [W1][W2]; Akamai Functions (Spin/Wasm), Agent Sandbox (Tech Preview), Akamai Inference (Beta) and EdgeWorkers (proposed) [S1][S2][S4]. [PM] |
| **Target Customer Segment** | Enterprises serving AI globally in gaming, financial services, media and retail, plus AI-native developers. [M1][M10][W2] [PM] |

> ⚠️ **Needs PM input:** HDR-1.2 (Sponsor; "TBD" was submitted, which is a placeholder, not an answer). The idea name is also open; the heading uses the project folder name (see reports/AI_at_the_Edge_idea_status.html).

# Idea

## Idea Statement
Enable Akamai's Edge platform to host VMs which can be used to deploy Functions and Akamai Inference at the edge having attached storage and custom local LLMs. [PM]

In plain words for a customer: Akamai Functions and Inference is now at the Akamai Edge, giving vast scale, security and performance for customers using it. [PM]

Context (Weak): Akamai's docs describe a stack where Functions (Wasm) runs agent and application logic, the Agent Sandbox runs agent-generated code safely, and Akamai Inference (Beta) supplies models. The PM idea adds a VM layer on Edge servers to host these [S1][S3][S4]. Akamai frames the problem as a "latency wall" between centralized single-region inference and real-time AI (vendor positioning, Weak) [S11].

Conflict with documented state (Strong): today Functions runs in 25+ Akamai Cloud regions and inference runs outside Functions, so running both on Edge servers inside VMs is a new deployment model with no documented support [S3][S6]. Whether this is roadmap, a new product or an internal pilot is open.

## Differentiation
**Why Akamai [PM]:** Akamai operates a massive global edge footprint spanning more than 4,350 locations across more than 130 countries with over 1,000 Tbps of network capacity, providing high-availability, low-latency routing and origin offload during peak global traffic events. Akamai is investing in building out a full-stack AI portfolio, starting with the NVIDIA stack behind the Akamai Inference Cloud, which was announced in October 2025 and includes a revamped developer experience, AI security and runtime protection, and edge-native containers. Recent innovations include Akamai Functions, an edge-ready WebAssembly (WASM) function platform as a service (fPaaS) built from its acquisition of Fermyon in December 2025, and AI-ready adaptive threat management in App & API Protector.

*Flagged differences from sources:* the PM's "more than 4,350 locations" differs from the "4,400+" in [W2][M1]; the PM figure applies. The Fermyon acquisition (Dec 2025), 130+ countries and 1,000+ Tbps are PM-stated and not in the collected sources.

**Versus alternatives:**
- Cloudflare is the nearest competitor: edge network, serverless GPU inference, agent platform (Durable Objects, Sandboxes, Agents SDK) and public per-token pricing. Workers AI and AI Gateway were unified in Aug 2026. — *Moderate* [M2][M6]; *Strong* (first-party recap) [W10]
- Fastly does not host inference. It competes on semantic caching, AI Firewall and cost control for third-party LLM calls. — *Moderate* [M3][M8]; *Weak* [W7]
- AWS keeps edge AI to lightweight logic (Lambda@Edge) and heavy inference in the cloud core. — *Moderate* [M5]; latency figures *Weak* [M15]
- Google and Azure address sovereignty through on-prem and air-gapped stacks, not CDN-edge inference. — *Weak* [M14][W15]

**Versus Akamai today:** Akamai already has an offer, Inference Cloud and AI Grid, with 4,400+ locations, request-level orchestration, semantic caching and Blackwell GPUs. No customers are named and no prices are published. — *Strong* (first-party, claims unverified) [W1][W2]; *Moderate* [M1][M7]. Akamai says centralized infrastructure stays best for training and frontier models. — *Strong* [W2]

EdgeWorkers (V8, CDN pipeline, every edge node) is the "traffic controller". Functions (Wasm/Spin, Akamai Cloud regions) is the "application server" for logic, APIs and AI inference endpoints. They are complementary. — *Strong* [S2][S3] Functions inherits Akamai CDN, API Acceleration and App & API Protector integration, can serve as a Property origin, and builds on open standards (Spin, Wasmtime, WASI). — *Strong* [S1][S2][S7][S9] The Agent Sandbox claims instant-start Wasm isolation, pay-per-invocation pricing and deny-by-default networking, works with any OpenAI-compatible model and integrates with Akamai Inference (Beta). Claims are unverified and unpriced. — *Weak* (vendor claims); *Strong* (OpenAI compatibility) [S4]

Possible differentiators (Weak, need validation): footprint scale, one provider across edge and core, built-in security and governance, transparent pricing (only Cloudflare publishes prices), and in-region inference for sovereignty buyers without customer-owned hardware [M1][M2][M3][M12][M14]. Akamai's paper says global leaders are about twice as likely to adopt multiregion or hybrid distribution (vendor-run, no method; Weak) [S11].

# Need

## Problem / Opportunity
Inference spend passes training in 2026 ($23.3B vs $19B) and is distributed and latency-sensitive. — *Moderate* [W4]. Agentic tasks use 5–30x more tokens than a chat query, so cost per task rises even as per-token cost falls. — *Moderate* [W3][W4]. More than 40% say cloud AI spend exceeds projections (vendor-sponsored, n=203). — *Moderate* [M12]

Buyers report peak latency misses (50%) and weak unit-economics visibility (77%, confirmed by the Akamai paper; 88.4% in a different sample). — *Weak* (vendor-run) [M9][S11]. Production GenAI is described as held to under 250 ms and 99.9+% availability, and 60% say proximity to users is critical, but most use single-region clouds. — *Weak* [S11]

**Unverified caveat:** the earlier claim that "64% need sub-250 ms" [M9] is *Weak* (unverified, conflicting). In [S11], 64% is the share using dynamic routing/fallback, and no percentage is given for the 250 ms target. Do not cite it as validated demand.

Other signals:
- Agent and bot traffic is growing (DataDome: +41.5% QoQ to about 25B requests), creating a need for agent identity and policy at the CDN layer. — *Moderate* [W6]. Caution: AI-specific requests were about 1.7% of DataDome customer traffic. — *Moderate* [W6]; *Weak* [W18]
- Developers building AI app builders, code-execution tools and multi-tenant SaaS need to run agent-written code without review. — *Moderate* [S4]
- EdgeWorkers is "intentionally constrained", leaving heavier edge logic without a CDN-adjacent home. Functions fills that gap. — *Strong* [S2][S3]
- Opportunity framing: the edge as a control and cost layer (caching, routing, token budgets, AI firewall) as well as a place to run models. — *Weak* [W2][W7][W10]
- Only 29% of CISOs report comprehensive agent controls (vendor survey). — *Weak* [W8]
- Edge AI use is about 10% of enterprises in 2025 and above two-thirds by 2029 (Gartner), but the forecast covers edge broadly, not CDN edge. The edge AI market is about $30B (2026e), mostly hardware. CDN-edge inference is unsized. — *Moderate* [W5][M4]; *Weak* [M13]

Who feels it most, how often, and the quantified cost today are only partly evidenced: organizations scaling AI globally are most likely to need sub-250 ms (80% vs 48.8% of API-first; origin sample unverified, *Weak* [M9]), and no source quantifies cost per customer.

> ⚠️ **Needs PM input:** NEED-1.2, NEED-1.3 (partial; the one-line problem statement is also open) (see reports/AI_at_the_Edge_idea_status.html)

## Target Customer
**Segment [PM]:** Enterprises serving AI globally in gaming, financial services, media and retail, plus AI-native developers. [M1][M10][W2]

**Buying role [PM]:** CIO, CTOs like profiles are the key enterprise buying roles. The using role was not stated.

Supporting evidence:
- Akamai's stated verticals are gaming (NPCs, sub-50 ms inference), financial services (personalization, fraud), media (transcoding, dubbing), retail (in-store AI) and physical AI. No named customers. — *Moderate* [M1][W1][W2]
- Developers and AI-native companies lead Cloudflare's segment (an AI company signed an $11M one-year Workers contract). — *Moderate* [M10]
- A $200M, four-year multi-thousand-GPU agreement shows at least one large buyer of dedicated capacity (unnamed). — *Moderate* [M1][W2]
- Functions users are developers who build with Spin and deploy with `spin aka deploy`. The Sandbox targets AI app builders, code-execution tools and multi-tenant SaaS. — *Strong* [S1][S4]
- Team accounts carry contract-defined limits, with custom limits via an Akamai representative, which suggests a sales-assisted enterprise motion. — *Moderate* [S5][S6]
- Regulated, sovereignty-driven buyers (government, finance, healthcare) are the target of Google and Azure on-prem stacks; European residency pressure matters. — *Weak* [M14][W5][W19]
- Top buying criteria in a vendor survey: privacy and sovereignty 53%, latency 43%, TCO 40%. Another source ranks latency first (see Risks & Unknowns). — *Moderate* [M12]
- Developers prefer API-level access to GPU rental. — *Weak* [W11][W12]
- Docs list illustrative verticals only; no named customers. — *Weak* [S3]. The Akamai paper's respondent profile is not visible, so it does not identify a segment. — *Weak* [S11]

> ⚠️ **Needs PM input:** NEED-2.2 (using role) (see reports/AI_at_the_Edge_idea_status.html)

# Proof

## Hypotheses
These are candidate hypotheses carried from the draft. They are not PM-confirmed and the docs offer no data for either (*Weak* [S4][S5]).

- Hypothesis (a): agent builders will pay for Wasm-isolated execution if start time and price beat container sandboxes. [PM]
- Hypothesis (b): Functions-hosted agent logic plus Akamai Inference (Beta) can meet a latency target the PM sets. [PM]
- Hypothesis (c): teams that lack unit-level cost tracking (77% per [S11]) would value built-in cost visibility, and teams using dynamic routing/fallback (64% per [S11]) would value resilient multi-model routing. Both need independent validation. — *Weak* [S11]

> ⚠️ **Needs PM input:** PROOF-1.2 (the PM's own riskiest assumptions about customer, value and feasibility), and PROOF-1.1 confirmation or rewrite (see reports/AI_at_the_Edge_idea_status.html)

## Early Evidence
Evidence is thin and mostly vendor-sourced. Strength labels follow each item.

- Akamai launched Inference Cloud (Oct 2025, 20 initial GPU locations) and AI Grid (Mar 2026). The $200M cluster agreement is the only disclosed commercial proof, with no quantified latency or cost results, named customers or pricing. — *Strong* (that the evidence is thin) [W1][W2]; *Moderate* [M1]
- Product maturity: Sandbox Tech Preview, Cron Tech Preview, KV Limited availability, Akamai Inference Beta (Sandbox page updated 2026-11-20). — *Strong* [S1][S4][S5]
- Documented Functions limits: Standard tier 20 MiB memory, 500 ms CPU, 15 s wall time; Extended 128 MiB, 1000 ms, 30 s. Sandbox steps are about one minute. Functions runs in "more than 25" regions (no list). — *Strong* [S4][S5]; *Moderate* [S6]
- No Functions latency percentiles, cold-start figures, adoption counts or pricing appear in the docs. The only latency figure is an illustrative "under 50 ms" session-validation example. — *Strong* (absence) / *Weak* (example) [S3][S6]
- Gaming "sub-50 ms inference" is Akamai's only quantified inference latency claim. — *Weak* [W2]
- Cloudflare Q3 2026: revenue $782.5M (+39%), agentic workloads cited, inference revenue undisclosed. — *Moderate* [M10]. Fastly Q4 2025 revenue $172.6M (+23%). — *Weak* [W17][W7]
- Pricing reference: Cloudflare Llama 3.1 8B FP8 Fast at $0.045 in / $0.384 out per million tokens; rates can change quickly. — *Strong* [M2]; *Weak* [W12]
- Demand surveys (Akamai n=200 x2, Cloudian n=203, Google/Omdia) are all vendor-linked. The n=200 figure cannot be verified from [S11], which shows no method or sample size. — *Weak* [M9][M11][M12][S11]
- Akamai paper figures (landing view only, vendor-run): 60% proximity critical, 64% dynamic routing/fallback, 77% lack unit-cost tracking. The 77% matches [M9]; the "64% need sub-250 ms" claim is unverified and conflicting. — *Weak* [S11][M9]
- Developer evidence of edge inference limits: variable first-token latency, limited catalog, no published p50/p95. — *Weak* [W14][W12]
- The Gartner reprint [S10] returned HTTP 403 and was not read; no analyst evidence is drawn from it. — *Strong* (that it was not read) [S10]
- Gap: no independent customer proof of paid CDN-edge inference adoption; no named customer case was found. — *Strong* (absence) [W2][S3]

## Risks & Unknowns
**Risks**
- Market size: hardware-heavy definitions inflate "edge AI". The CDN-edge inference segment is likely much smaller and unsized. — *Moderate* [M4]; *Weak* [M13]
- Frontier and large models stay centralized, capping the edge-inference share. — *Strong* [W2]; *Moderate* [M1]
- Competitive: Cloudflare leads developer mindshare and the platform bundle; Fastly offers control without GPU capex; hyperscalers hold enterprise on-prem and telco edge. — *Moderate* [M6][M10]; *Weak* [W7][W15]. Semantic caching and gateways can cut cloud LLM costs without edge GPUs. — *Weak* [M3]
- Demand: many enterprise use cases tolerate 250-500 ms, and sub-millisecond edge AI may not pay back. — *Weak* [M9][M16]. Vendor-sourced demand data may overstate demand. — *Weak* [M3][M9][M12]
- Evidence risk: the "64% need sub-250 ms" figure [M9] is unverified and conflicts with [S11]. — *Weak*
- Security: silent cloud fallback can break edge sovereignty (*Moderate* [W9]); agent identity spoofing and undeclared agentic browsers evade crawler-name controls (+45% Feb-Jul 2026) (*Moderate* [W6]; *Weak* [W22]); prompt injection and data leakage are top agent risks (*Weak* [W8][W16]).
- Technical and maturity: preview and beta labels, no GA date or pricing, undated plans for microVM and long-running stateful Sandbox components. — *Strong* [S4][S6]. Memory of 20-128 MiB, a 128 MiB bundle cap and 20 deploys per account per hour rule out hosting models in Functions. Other limits: 50 functions per account, 10,000 subrequests per minute per Function, KV 50 writes/s, no managed PostgreSQL or Redis yet. — *Strong* [S2][S5]
- Footprint gap: Functions runs in 25+ Akamai Cloud regions while EdgeWorkers and AI Grid cite thousands of locations. Only the HTTP trigger is supported and Cron jobs are not guaranteed on time. — *Strong* [S2][S5][S6][S8]
- Capacity and price: few GPUs per POP at distributed sites; per-model price volatility and complex usage billing. — *Weak* [W12][W14]

**Research conflicts (unresolved)**
- Inference on Functions: [S2] lists "AI inference" and "AI inference endpoints" as Functions workloads, while [S3] says "inference itself runs outside of functions". Reading: Functions hosts the endpoint and calling logic, not the model. Needs PM or Akamai confirmation.
- Wall time: [S2] says "30 seconds default, extendable" while [S5] gives Standard 15 s and Extended 30 s. [S5] governs until confirmed.
- Footprint: Functions in 25+ cloud regions [S6], EdgeWorkers on all edge locations [S2], AI Grid at 4,400+ locations [W2][M1]. These are different layers. The PM's 4,350+ differs from 4,400+ (PM figure shown).
- Limits: [S4] says Sandbox CPU and memory limits exist but gives no values; [S5] gives Functions limits only.
- Survey figure: "64% need sub-250 ms" [M9] vs [S11] (64% = dynamic routing/fallback). Unverified.
- Buying criteria: privacy/sovereignty first (Cloudian 53%) vs latency first (blog framework). — [M12][M16]
- Sub-250 ms need: 80% (global-scale organizations) vs 48.8% (API-first). — [M9]
- "Edge AI" in analyst forecasts means devices and sites, whereas Akamai means CDN-edge GPUs. — [W5][W2]
- Cloudflare pricing from third parties conflicts; the first-party table [M2] governs over [W12][M16]. Bot share: 57.5% automated vs about 1.7% AI-specific. — [W18][W6]

**Unknowns**
- Is the VM-on-Edge-servers idea roadmap, a new product or an internal pilot? What VM resources (storage, GPU) exist on Edge servers? [S3][S6]
- Sources for the PM-stated 4,350+ locations, 130+ countries, 1,000+ Tbps and the Fermyon acquisition.
- Where the 64% sub-250 ms figure comes from; whether [M9] and [S11] are the same survey; independent validation of 60%, 64% and 77%. Full paper (method, n, respondents) needed. [S11][M9]
- Gartner reprint content [S10] (403).
- Named, quantified customer cases for CDN-edge inference; sizing of the CDN-edge inference segment; published latency percentiles and cost per token. [M1][W2][S3][M4][M13][W12][W14]
- Akamai pricing and packaging (Functions, Sandbox, Inference Beta); what exactly Akamai Inference (Beta) is; how Functions, Sandbox, Inference Cloud and AI Grid fit as one architecture; GA status and cold starts; Functions region list and sovereignty fit; whether the Standard tier suffices for agent logic. [S1][S4][S5][S6][W2]
- Regulations that require in-region inference, and which agentic use cases need the edge rather than centralized orchestration. [W19][M6]
- Not collected or not covered: AWS, Google and Azure edge pricing and GPU availability; Akamai vs Cloudflare benchmarks; per-vendor compliance features; other competitors (Vercel, Netlify, Fly.io, Lumen, Equinix, telco edge); primary sources behind 403 or snippet-only results. [M5][M14][M9][M11][W3][W18][S10]

# Next

## Next Experiments
**Cheapest next step [PM]:** Candidate experiment 1: Deploy a VM on few Edge servers and install Akamai Functions on them. Have internal Akamai Functions based applications use them to measure end-to-end latency, performance and related security. Candidate experiment 2: deploy a sample agent to the Sandbox with an OpenAI-compatible model and Akamai Inference (Beta) to measure end-to-end latency and step duration against the Standard and Extended tiers. In parallel, compare the current Sandbox limits, Inference (Beta) terms and pricing. [S4][S5]

**Who [PM]:** Potential built Teams: Edge Servers, Akamai Functions, STG, Mapper.

Also proposed (Weak): obtain the full "State of AI Inference 2026" report (method, n, respondent profile) and the Gartner reprint via authenticated access or a PM-supplied copy in `references/`, then re-run references research. [S10][S11]

> ⚠️ **Needs PM input:** NEXT-1.2 (by-when, and the result that would change the decision) (see reports/AI_at_the_Edge_idea_status.html)

## Recommendation
**Pursue.** This is the PM's recommendation and decision. [PM]

For context, the docs alone support only a "validate before committing" stance because key products are in preview or beta (*Weak* [S4]). This is not the PM's reasoning.

> ⚠️ **Needs PM input:** NEXT-2.2 (reasoning and what would change the recommendation; none recorded) (see reports/AI_at_the_Edge_idea_status.html)

---
## Drafting notes (remove before sharing)
- Context used: v5 · Stage: Idea (snapshot stage blank; default used) · Generated: 2026-12-08
- Answered 17 · Partial 5 · Unanswered 3 (all sections required; 25 questions incl. 6 header; template sections only: 12 / 5 / 2)
- Heading uses the project folder name because Idea name is blank in the Snapshot.
