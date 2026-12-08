# PROJECT CONTEXT: AI_at_the_Edge
_Version: v6 · Created: 2026-12-08 by /project-research AI_at_the_Edge --references · Based on: v5 · Research used: references v3, market v1, internet v1_
<!--
The project's single source of truth. /project-scope writes the idea brief ONLY from this file.
Versioned: never edit an older version. Each update is saved as the next file (AI_at_the_Edge_context_v<N+1>.md).
Built by the context-curator agent (auto-update after research), or by /project-init (v1).
Every fact carries a source tag: [S#] references · [M#] market · [W#] internet · [PM] PM decision.
-->

## 1. Snapshot
| Field | Value |
|---|---|
| Project folder | AI_at_the_Edge |
| Project type | idea |
| Idea name | |
| One-line problem / opportunity | |
| Target customer segment | Enterprises serving AI globally in gaming, financial services, media and retail, plus AI-native developers. [PM] (answers HDR-1.6; cites [M1][M10][W2]) |
| Idea owner | Santanu Pathak [PM] |
| Sponsor | |
| Document status | First Draft [PM] |
| Date | 1st December 2026 [PM] |
| Related product / program | Akamai Inference Cloud (Oct 2025) and AI Grid (Mar 2026) (proposed) [W1][W2]; Akamai Functions (Spin/Wasm), Agent Sandbox (Tech Preview), Akamai Inference (Beta) and EdgeWorkers (proposed) [S1][S2][S4]. [PM] (answers HDR-1.5) |
| Known constraints | Frontier and large-model work stays centralized, per Akamai itself (proposed [M1][W2]); the CDN-edge inference segment is unsized (see §5); inference runs outside Functions, and Sandbox and Inference are Tech Preview/Beta, and Functions Standard tier is 20 MiB memory and 500 ms CPU (proposed [S3][S4][S5]); demand statistics are vendor-run with no visible method and the Gartner reprint is gated (proposed [S10][S11]); internal Ghost-in-VM PoC ran with side-channel mitigations off (must be on for third-party tenants, cost unmeasured), production hypervisor undecided, no noisy-neighbor test, and no evidence for hosting Functions (Wasm) or Akamai Inference in the VMs (proposed [S12][S13]) |

## 2. Key facts (top 10, cited)
- Akamai already has an offer: Inference Cloud (Oct 2025) and AI Grid (Mar 2026) across 4,400+ locations, with NVIDIA Blackwell GPUs. It is by request only, with no named customers and no published price. — *Strong* [W1][W2][M1]
- The only disclosed commercial proof is a $200M, four-year GPU cluster agreement with an unnamed provider. — *Moderate* [M1][W2]
- Akamai's own developer docs say "inference itself runs outside of functions". Akamai Functions (Wasm, 25+ Akamai Cloud regions) hosts logic and endpoints, not models, and is not on every CDN node. — *Strong* [S3][S6]; conflicting wording in [S2] (see §5)
- Maturity: Agent Sandbox is Tech Preview, Akamai Inference is Beta, Cron is Tech Preview and KV is Limited availability. No GA dates, pricing, cold-start figures or customers are published. — *Strong* [S1][S4][S5][S6]
- Gartner: inference spend passes training in 2026 ($23.3B vs $19B) and is 59% of AI-optimized IaaS in 2027. — *Moderate* [W4]
- Agentic tasks use 5–30x more tokens than a chatbot query, so cost control matters as much as latency. — *Moderate* [W3][W4]
- Cloudflare is the closest like-for-like competitor (edge network, serverless GPU inference, agent platform) and the only one with public per-token pricing: $0.011 per 1,000 Neurons above 10,000/day free. Q3 2026 revenue was $782.5M (+39%), with agentic workloads credited; inference revenue is not disclosed. — *Strong* (pricing) [M2]; *Moderate* [M6][M10]
- Fastly positions the edge as a control layer (AI Firewall, Runtime Control, semantic cache) and does not host inference. Akamai's surveys say 77% lack inference unit-economics tracking (matches the Akamai paper [S11]; vendor-run, n=200 per [M9], not verifiable from [S11]). CORRECTION: the earlier claim "64% need sub-250 ms" (from [M9]) is unverified and conflicting; in [S11] 64% is the share using dynamic routing/fallback, and no percentage is given for the 250 ms target. — *Moderate* [M3][M8]; *Weak* [W7][M9][S11]; 64% sub-250 ms claim *Weak* (unverified, conflicting)
- Analyst "edge AI" forecasts (Gartner >2/3 of enterprises by 2029; IDC half of inference at edge by 2030) mostly mean devices and sites, not CDN POPs. Edge AI market is about $30B (2026e), mostly hardware, and CDN-edge inference is unsized. — *Moderate* [M4][W5]; *Weak* [M13]
- Security and sovereignty are the main buyer concerns. A test showed an edge-local agent silently falling back to a cloud API. — *Moderate* [W9]; *Weak* [W8][W19]
- NEW (internal PoC): unchanged Ghost ran inside Type 1 (Proxmox VE/KVM) VMs on Caribou and Ferret edge servers with regression parity (about 800k tests) and matching server-side latency at P90-P99. Aggregate HOC-hit throughput was +35% (Caribou, 5 VMs) and +65% (Ferret, 12 VMs) from using idle CPU. The Ferret baseline is a non-production binary. Side-channel mitigations were off, so the gain may not hold for third-party tenants. — *Strong* (first-party, internal, not externally reviewed) [S12][S13]
- NEW (coverage gap): the PoC proves VM feasibility for Ghost only. Neither [S12] nor [S13] tests hosting Functions (Wasm) or Akamai Inference; co-location with MCS and a Fermyon Function rests on one sentence in [S13] with no data, and no GPU or inference content exists. — *Strong* (absence) [S12][S13]; claim itself *Weak* [S13]

## 3. PM decisions & clarifications
<!-- [PM] YYYY-MM-DD: decision. These override conflicting sources. -->
- [PM] 2026-12-08: Santanu Pathak (answers HDR-1.1, Idea Owner)
- [PM] 2026-12-08: First Draft (answers HDR-1.3, Document Status)
- [PM] 2026-12-08: 1st December 2026 (answers HDR-1.4, Date)
- [PM] 2026-12-08: Akamai Inference Cloud (Oct 2025) and AI Grid (Mar 2026) (proposed) [W1][W2]; Akamai Functions (Spin/Wasm), Agent Sandbox (Tech Preview), Akamai Inference (Beta) and EdgeWorkers (proposed) [S1][S2][S4]. (answers HDR-1.5)
- [PM] 2026-12-08: Enterprises serving AI globally in gaming, financial services, media and retail, plus AI-native developers. [M1][M10][W2] (answers HDR-1.6)
- [PM] 2026-12-08: Enable Akamai's Edge platform to host VMs which can be used to deploy Functions and Akamai Inference at the edge having attached storage and custom local LLMs. (answers IDEA-1.1)
- [PM] 2026-12-08: Akamai Functions and Inference is now at the Akamai Edge, giving vast scale, security and performance for customers using it. (answers IDEA-1.2)
- [PM] 2026-12-08: Akamai operates a massive global edge footprint spanning more than 4,350 locations across more than 130 countries with over 1,000 Tbps of network capacity, providing high-availability, low-latency routing and origin offload during peak global traffic events. Akamai is investing in building out a full-stack AI portfolio, starting with the NVIDIA stack behind the Akamai Inference Cloud, which was announced in October 2025 and includes a revamped developer experience, AI security and runtime protection, and edge-native containers. Recent innovations include Akamai Functions, an edge-ready WebAssembly (WASM) function platform as a service (fPaaS) built from its acquisition of Fermyon in December 2025, and AI-ready adaptive threat management in App & API Protector. (answers IDEA-2.2)
- [PM] 2026-12-08: CIO, CTOs like profiles are the key enterprise buying roles. (answers NEED-2.2)
- [PM] 2026-12-08: Agent builders will pay for Wasm-isolated execution if start time and price beat container sandboxes. (answers PROOF-1.1; submitted as [PM], identical to the candidate hypothesis (a) already in §4 PROOF-1, so treat as an unchanged candidate, not new PM wording)
- [PM] 2026-12-08: Functions-hosted agent logic plus Akamai Inference (Beta) can meet a latency target the PM sets. (answers PROOF-1.2; submitted as [PM], identical to candidate hypothesis (b) in §4 PROOF-1, an unchanged candidate. It is a hypothesis, not a named riskiest assumption; the PM's own riskiest assumptions about customer, value and feasibility remain open)
- [PM] 2026-12-08: Pursue (answers NEXT-2.1; this is the PM's recommendation)
- [PM] 2026-12-08: Candidate experiment 1: Deploy a VM on few Edge servers and install Akamai Functions on them. Have internal Akamai Functions based applications use them to measure end-to-end latency, performance and related security. Candidate experiment 2: deploy a sample agent to the Sandbox with an OpenAI-compatible model and Akamai Inference (Beta) to measure end-to-end latency and step duration against the Standard and Extended tiers. In parallel, compare the current Sandbox limits, Inference (Beta) terms and pricing. [S4][S5] (answers NEXT-1.1)
- [PM] 2026-12-08: Potential built Teams: Edge Servers, Akamai Functions, STG, Mapper (answers NEXT-1.2)
- Not recorded: HDR-1.2 (Sponsor) was submitted as "TBD", a placeholder and not an answer. The field stays open.
- Conflict notes: the PM idea (VMs on Edge servers hosting Functions and Inference) differs from the documented state, where Functions runs in 25+ Akamai Cloud regions and inference runs outside Functions [S3][S6]. The PM's "more than 4,350 locations" differs from the "4,400+" in [W2][M1] (PM figure applies). The Fermyon acquisition (Dec 2025), 130+ countries and 1,000+ Tbps are PM-stated and not in the collected sources.
- Conflict note (v6, [S12][S13]): the PM idea is supported only partly. VM feasibility for Ghost on edge servers is evidenced (Strong); hosting Functions (Wasm) and Akamai Inference in those VMs is unevidenced. [S13] describes Functions on edge servers as a target state while [S6] shows Functions in 25+ cloud regions today. The PM idea statement stands unchanged.

## 4. Idea evidence (by template section)
<!-- One block per template section (IDs match the idea question index: pm.py questions AI_at_the_Edge). Facts only, cited, with strength (Strong/Moderate/Weak).
     Write "- No evidence yet." when nothing is known. The idea-brief writer may only use what is written here. -->

### IDEA-1 · Idea › Idea Statement
- [PM] Idea (IDEA-1.1): Enable Akamai's Edge platform to host VMs which can be used to deploy Functions and Akamai Inference at the edge having attached storage and custom local LLMs.
- [PM] Customer wording (IDEA-1.2): Akamai Functions and Inference is now at the Akamai Edge, giving vast scale, security and performance for customers using it.
- Inference: Akamai's docs describe a stack where Functions (Wasm, Akamai Cloud regions) runs agent and application logic, the Agent Sandbox runs agent-generated code safely, and Akamai Inference (Beta) supplies models. The idea statement should say which layer it covers. The PM idea adds a VM layer on Edge servers to host these. — *Weak* [S1][S3][S4]
- Akamai frames the problem as a "latency wall" between centralized single-region inference and real-time AI, answered by "distributed intelligence" nearer to users. — *Weak* (vendor positioning) [S11]
- Constraint on the PM idea: today Functions runs in 25+ cloud regions and inference runs outside Functions, so running both on Edge servers inside VMs is a new deployment model with no documented support in the public docs. — *Strong* [S3][S6]
- Closest internal statement of the idea: encapsulate Ghost in a virtual environment so Ghost, MCS (OCI containers) and Akamai Functions (Fermyon) share the same physical edge servers, so the Edge Entrypoint supports OCI containers and Wasm functions as well as EdgeWorkers. — *Moderate* [S13]
- Scope note: the internal work virtualizes Ghost (delivery) and co-locates compute tenants. The VM hosts Ghost only; it does not describe VMs that host Functions or Akamai Inference. The PM idea is therefore supported partly (VM feasibility for Ghost yes; Functions/Inference hosting unevidenced). — *Strong* (observed absence) [S12][S13]
- Conflict: [S13] treats Functions on edge servers (FF/ESSL) as a future vision, while [S6] places Functions in 25+ Akamai Cloud regions today. This is a roadmap gap, not an error. — *Strong* [S6][S13]

### IDEA-2 · Idea › Differentiation
- [PM] Why Akamai (IDEA-2.2): Akamai operates a massive global edge footprint spanning more than 4,350 locations across more than 130 countries with over 1,000 Tbps of network capacity, providing high-availability, low-latency routing and origin offload during peak global traffic events. Akamai is investing in building out a full-stack AI portfolio, starting with the NVIDIA stack behind the Akamai Inference Cloud, which was announced in October 2025 and includes a revamped developer experience, AI security and runtime protection, and edge-native containers. Recent innovations include Akamai Functions, an edge-ready WebAssembly (WASM) function platform as a service (fPaaS) built from its acquisition of Fermyon in December 2025, and AI-ready adaptive threat management in App & API Protector.
- Cloudflare is the nearest competitor: edge network, serverless GPU inference, agent platform (Durable Objects, Sandboxes, Agents SDK) and public per-token pricing. Workers AI and AI Gateway were unified in Aug 2026. — *Moderate* [M2][M6]; *Strong* (recap, first-party) [W10]
- Fastly does not host inference. It competes on semantic caching, AI Firewall and cost control for third-party LLM calls. — *Moderate* [M3][M8]; *Weak* [W7]
- AWS keeps edge AI to lightweight logic (Lambda@Edge) and heavy inference in the cloud core. GPU-capable edge (Local Zones, Wavelength) is separate. — *Moderate* [M5]; latency figures *Weak* [M15]
- Google and Azure address sovereignty through on-prem and air-gapped stacks, not CDN-edge inference. — *Weak* [M14][W15]
- Akamai's claims: 4,400+ locations, request-level orchestration across edge, regional and core, semantic caching, Akamai Functions (Wasm) and EdgeWorkers, Blackwell GPUs. No customers named, no prices. — *Strong* (first-party, claims unverified) [W1][W2]; *Moderate* [M1][M7]
- Akamai says centralized infrastructure remains best for training and frontier models, and the grid extends inference outward. — *Strong* [W2]
- Inference: possible differentiators are footprint scale, one provider across edge and core, built-in security and governance, and transparent pricing (only Cloudflare publishes prices). — *Weak* [M1][M2][M3]
- Inference: sovereignty buyers could be served by in-region CDN-edge inference without customer-owned hardware. Needs validation. — *Weak* [M12][M14]
- Functions and EdgeWorkers are complementary layers. EdgeWorkers (V8, CDN pipeline, every edge node) is the "traffic controller". Functions (Wasm/Spin, Akamai Cloud regions) is the "application server" for logic, APIs and AI inference endpoints. — *Strong* [S2][S3]
- Functions inherits Akamai CDN, API Acceleration and App & API Protector integration, and can serve as a Property origin (origin type "Functions"). Open standards base: Spin, Wasmtime, WASI; Rust, JavaScript/TypeScript, Python and Go are production-grade. — *Strong* [S1][S2][S7][S9]
- The Agent Sandbox claims instant-start Wasm isolation, global Akamai Cloud deployment and pay-per-invocation pricing against proprietary and container-heavy options. Network is deny-by-default and risky APIs are removed. It works with any OpenAI-compatible model and integrates with Akamai Inference (Beta). Claims are unverified and unpriced. — *Weak* (vendor claims) [S4]; *Strong* (OpenAI-compatible, Inference integration) [S4]
- Constraint on the "edge inference" story: inference runs outside Functions, and Functions runs in 25+ regions, not on every CDN node. — *Strong* [S3][S6]
- Akamai's paper says global leaders are about twice as likely to adopt multiregion or hybrid distribution, and that traffic steering is used as a stopgap for rigid infrastructure. Possible angle (distribution plus routing), but vendor-run and without method. The "64%" attached to traffic steering/routing is the figure that [M9] mislabelled as sub-250 ms. — *Weak* [S11]
- Internal differentiating asset: Akamai owns a distributed fleet of edge servers with a delivery workload already on them. Co-locating compute there, instead of buying separate hardware, could add edge compute without new points of presence and, per the document, sidesteps ISP right-of-first-refusal limits. — *Moderate* [S13]
- Layered resource control (hard CPU/RAM/disk/SR-IOV partitioning under a hypervisor) is meant to let delivery and compute share a machine; dynamic reallocation ("Ghost can claim CPU when delivery spikes") is a design goal not shown in the PoC. — *Weak* (stated goal) [S13][S12]
- Software-defined provisioning could let workloads move between core cloud regions and the Edge Entrypoint without hardware-specific refactoring. Stated as future, untested. — *Weak* [S13]

### NEED-1 · Need › Problem / Opportunity
- Inference spend passes training in 2026 and is distributed and latency-sensitive. — *Moderate* [W4]
- Agentic tasks use 5–30x more tokens than a chat query, so cost per task rises even as per-token cost falls (Gartner: 1T-parameter inference more than 90% cheaper by 2030). — *Moderate* [W3][W4]
- Buyers report peak latency misses (50%) and weak unit-economics visibility (77%; 88.4% in a different sample). The 77% figure is confirmed by the Akamai paper [S11]. — *Weak* (Akamai surveys) [M9][S11]
- Production GenAI is described as held to under 250 ms response and 99.9+% availability, and 60% say proximity to users is critical, but most use single-region clouds. No percentage for the 250 ms target is given. The earlier "64% need sub-250 ms" claim [M9] is NOT confirmed by [S11]: 64% there is use of dynamic routing/fallback. — *Weak* (vendor, method not shown) [S11]; 64% sub-250 ms *Weak* (unverified, conflicting) [M9][S11]
- More than 40% say cloud AI spend exceeds projections. — *Moderate* (vendor-sponsored, n=203) [M12]
- Edge AI use at about 10% of enterprises in 2025 and above two-thirds by 2029 (Gartner). The forecast covers edge broadly, not CDN edge. — *Moderate* [W5]
- Edge AI market is about $30B (2026e), 21.7% CAGR, 51.8% hardware. The CDN-edge inference segment is unsized. — *Moderate* [M4]; *Weak* [M13]
- Agent and bot traffic is growing (DataDome: +41.5% QoQ to about 25B requests; 99.3% of sampled Muse requests came from cloud and CDN infrastructure), creating a need for agent identity and policy at the CDN layer. — *Moderate* [W6]
- Agentic traffic is cited as a growth driver by Cloudflare management and Fastly. — *Moderate* [M10]; *Weak* [M3]
- Caution: "bots exceed humans" covers all automation. AI-specific requests were about 1.7% of DataDome customer traffic. — *Moderate* [W6]; *Weak* [W18]
- Opportunity framing: the edge as a control and cost layer (caching, routing, token budgets, AI firewall) as well as a place to run models. — *Weak* [W2][W7][W10]
- Only 29% of CISOs report comprehensive agent controls (vendor survey). — *Weak* [W8]
- Developers building AI app builders, code-execution tools and multi-tenant SaaS need to run agent-written code without human review. The Sandbox targets this need. — *Moderate* [S4]
- EdgeWorkers is "intentionally constrained" (low CPU, memory, time), leaving heavier edge logic (relational data, API orchestration, SSR, media processing) without a CDN-adjacent home. Functions fills that gap. — *Strong* [S2][S3]
- Illustrative control-plane example: a Function exposes token revocation as an OpenAPI interface and as an MCP server for agent control. — *Weak* [S3]
- Internal problem: edge compute products need physically separate hardware from Ghost, which raises Network CapEx and strands compute. Delivery grew -5% YoY exiting 2025 and must find 10% YoY efficiency (figures stated without source). — *Moderate* [S13]
- Quantified underuse: Ghost on large servers leaves about 60% CPU idle (Caribou bare metal CPU 40.81% HTTP, 39.97% SSL). — *Strong* [S12]
- The AI-Grid need is stated in one sentence ("network caches, routes, and streams AI inference ... Agentic Front Door") without design or data. — *Moderate* [S13]
- Public-sector demand (IL5/IL6-grade isolation for partners) is cited as a reason, with no customer evidence. IL5/IL6 is an aspiration, not a finding. — *Weak* [S13]

### NEED-2 · Need › Target Customer
- [PM] Buying role (NEED-2.2): CIO, CTOs like profiles are the key enterprise buying roles. The using role was not stated.
- [PM] Segment (HDR-1.6): Enterprises serving AI globally in gaming, financial services, media and retail, plus AI-native developers. [M1][M10][W2]
- Akamai's stated verticals: gaming (NPCs, sub-50 ms inference), financial services (personalization, fraud), media (transcoding, dubbing), retail (in-store AI), physical AI. No named customers. — *Moderate* [M1][W1][W2]
- Developers and AI-native companies lead Cloudflare's segment (an AI company signed an $11M one-year Workers contract). — *Moderate* [M10]
- Regulated, sovereignty-driven buyers (government, finance, healthcare) are the target of Google and Azure on-prem stacks. Buyers with residency pressure, notably in Europe, care where inference runs. — *Weak* [M14][W5][W19]
- Organizations scaling AI globally are most likely to need sub-250 ms (80% vs 48.8% of API-first). Separate from the disputed 64% figure; origin sample unverified. — *Weak* [M9]
- Developers prefer API-level access to GPU rental. Production teams move to dedicated hosts when catalog or latency limits bite. — *Weak* [W11][W12]
- A $200M, four-year multi-thousand-GPU agreement shows at least one large buyer of dedicated capacity (unnamed). — *Moderate* [M1][W2]
- Top buying criteria in a vendor survey: privacy and sovereignty 53%, latency 43%, TCO 40%. Sources disagree on the ranking (see §5). — *Moderate* [M12]
- Functions users are developers who build with Spin and deploy with `spin aka deploy`. Sandbox targets AI app builders, code-execution tools and multi-tenant SaaS. — *Strong* [S1][S4]
- Docs list illustrative verticals only (retail APIs and sessions, financial data, media and news SSR, digital assets, SaaS, streaming). No named customers. — *Weak* [S3]
- Team accounts carry contract-defined limits and custom limits come via an Akamai representative, which suggests a sales-assisted enterprise motion. Personal accounts are for experimentation. — *Moderate* [S5][S6]
- The Akamai paper's respondent profile is not visible, so it does not identify a target customer segment. — *Weak* (absence) [S11]
- Internal consumers of the capability: Akamai Delivery (cost), Edge Compute/ASAP (MCS, Functions) and public sector partners (isolation). Workloads named: MCH, CloudWrapper, ES-LT. — *Moderate* [S12][S13]

### PROOF-1 · Proof › Hypotheses
- [PM] (PROOF-1.1, submitted as PM wording): Agent builders will pay for Wasm-isolated execution if start time and price beat container sandboxes. Note: identical to candidate (a) below, an unchanged candidate.
- [PM] (PROOF-1.2, submitted as PM wording): Functions-hosted agent logic plus Akamai Inference (Beta) can meet a latency target the PM sets. Note: identical to candidate (b) below, an unchanged candidate. The PM's own riskiest assumptions about customer, value and feasibility are still open (see §5).
- Candidate hypotheses (Inference): (a) agent builders will pay for Wasm-isolated execution if start time and price beat container sandboxes; (b) Functions-hosted agent logic plus Akamai Inference (Beta) can meet a latency target the PM sets. The docs offer no data for either. — *Weak* [S4][S5]
- Candidate hypothesis (Inference): teams that lack unit-level cost tracking (77% per [S11]) would value built-in cost visibility; teams using dynamic routing/fallback (64% per [S11]) would value resilient multi-model routing. Both need independent validation. — *Weak* [S11]
- Hypotheses stated by the internal documents: (a) virtualizing Ghost lets compute tenants share edge servers at low risk to delivery; (b) pooling stranded CPU yields the 10% YoY efficiency gain. (b) rests on rps and per-core gains with a non-like-for-like baseline and no cost model. — *Moderate* [S12][S13]
- Candidate hypothesis (Inference): low-CPU, spiky, stateless Functions workloads can run on idle Ghost-server capacity without raising delivery latency beyond the 1-2 ms server-side TTFB seen in the PoC. Not tested; PoC ran Ghost only. — *Weak* [S12]

### PROOF-2 · Proof › Early Evidence
- Akamai launched Inference Cloud (Oct 2025, 20 initial GPU locations) and AI Grid (Mar 2026). The $200M cluster agreement is the only disclosed commercial proof, with no quantified latency or cost results, named customers or pricing. — *Strong* (that evidence is thin) [W1][W2]; *Moderate* [M1]
- Cloudflare Q3 2026: revenue $782.5M (+39%), raised guidance, agentic workloads cited, inference revenue undisclosed. — *Moderate* [M10]
- Fastly Q4 2025 revenue $172.6M (+23%), with market enthusiasm tied to agent-governance launches. — *Weak* [W17][W7]
- Demand surveys: Akamai n=200 (x2), Cloudian n=203, Google/Omdia (n unconfirmed). All are vendor-linked. The n=200 figure cannot be verified from [S11], which shows no method or sample size. — *Weak* [M9][M11][M12][S11]
- Akamai paper figures (landing view only): 60% proximity critical, 64% dynamic routing/fallback, 77% lack unit-cost tracking. Vendor-run. 77% matches [M9]. The "64% need sub-250 ms" claim in [M9] does not match [S11] and is unverified/conflicting. — *Weak* [S11][M9]
- Gartner reprint [S10] returned HTTP 403, so it was not read and no analyst evidence is drawn from it. — *Strong* (that it was not read) [S10]
- Pricing reference: Cloudflare Llama 3.1 8B FP8 Fast at $0.045 in / $0.384 out per million tokens. Rates can change quickly (one model +140% from Dec 1, 2026). — *Strong* [M2]; *Weak* [W12]
- Developer evidence of edge inference limits: variable first-token latency, limited catalog, no published p50/p95. — *Weak* [W14][W12]
- Gaming "sub-50 ms inference" is Akamai's only quantified latency claim for inference. — *Weak* [W2]
- Gap: no independent customer proof of paid CDN-edge inference adoption. No named customer case was found in the market, internet or references runs. — *Strong* (absence) [W2][S3]; see §5.
- Product maturity today: Sandbox Tech Preview, Cron Tech Preview, KV Limited availability, Akamai Inference Beta (Sandbox page updated 2026-11-20). — *Strong* [S1][S4][S5]
- Documented Functions limits: Standard tier 20 MiB memory, 500 ms CPU, 15 s wall time; Extended 128 MiB, 1000 ms, 30 s. Sandbox supports steps of about one minute. Functions runs in "more than 25" regions (no list). — *Strong* [S4][S5]; *Moderate* [S6]
- No Functions latency percentiles, cold-start figures, adoption counts or pricing appear in the nine docs. The only latency figure is an illustrative "under 50 ms" session-validation example. — *Strong* (absence) / *Weak* (example) [S3][S6]
- Feasibility (internal PoC, three weeks): Ghost and the full ALSI stack ran unchanged inside Proxmox VE/KVM (Type 1) VMs on Caribou (96 threads) and Ferret (192 threads); about 800k regression tests matched bare metal. — *Strong* (first-party, not externally reviewed) [S12][S13]
- Throughput: HTTP HOC-hit 122,052 rps (5 VMs) vs 91,579 (Caribou bare metal), +35%; 422,000 (12 VMs) vs 254,532 (Ferret bare metal), +65%; SSL +23% on Caribou. The gain comes from idle CPU use, not lower virtualization cost. The Ferret baseline is a non-production binary. — *Strong* [S12]
- Latency: server-side TTFB P90-P99 0-1 ms on bare metal and VMs; P99.5 rises 1 ms to 2 ms on VMs in HTTP tests. Disk-served requests (MIDO, 1 VM) P99 9.7 ms vs 16.9 ms bare metal, with NVMe vs SSD differences. — *Strong* [S12]
- Overhead: 1 VM vs X8 bare metal at 1,800 rps CPU 20.1% vs 27%; memory about 2.2-2.45 GB per Ghost VM. — *Strong* [S12]
- Isolation design: own IP, MAC, serial, network stack, iptables and TCP/TLS characteristics per VM; vCPU pinning aligned to CCD boundaries; SR-IOV bandwidth partitioning. — *Strong* (design) [S12][S13]
- Co-location of Ghost with one MCS instance and one Fermyon Function is claimed confirmed in one sentence of [S13]; no data in [S12]. — *Weak* (claim without data) [S13][S12]
- Neither document contains Functions (Wasm), Akamai Inference, inference or GPU measurements; the edge hardware described is CPU and NVMe only. — *Strong* (absence) [S12][S13]

### PROOF-3 · Proof › Risks & Unknowns
- Hardware-heavy definitions inflate "edge AI" size. The CDN-edge inference segment is likely much smaller and unsized. — *Moderate* [M4]; *Weak* [M13]
- Frontier and large models stay centralized, which caps the edge-inference share. — *Strong* [W2]; *Moderate* [M1]
- Competitive: Cloudflare leads developer mindshare and the platform bundle. Fastly offers control without GPU capex. Hyperscalers hold enterprise on-prem and telco edge. — *Moderate* [M6][M10]; *Weak* [W7][W15]
- Semantic caching and gateways can cut cloud LLM costs without edge GPUs, reducing the need for edge inference. — *Weak* [M3]
- Many enterprise use cases tolerate 250-500 ms, and sub-millisecond edge AI may not pay back in ROI. — *Weak* [M9][M16]
- Vendor-sourced demand data (Akamai, Fastly, Cloudflare, Cloudian) may overstate demand. — *Weak* [M3][M9][M12]
- Evidence risk: the "64% need sub-250 ms" figure in [M9] is not confirmed by the Akamai paper [S11], where 64% is dynamic routing/fallback use. Do not cite it as validated demand until the source is confirmed. — *Weak* (unverified, conflicting) [S11][M9]
- Silent cloud fallback can break edge sovereignty, and resource exhaustion could induce it. — *Moderate* [W9]
- Agent identity spoofing and undeclared agentic browsers evade crawler-name controls (spoofing +45% Feb-Jul 2026). — *Moderate* [W6]; *Weak* [W22]
- Prompt injection and data leakage are the top agent risks. MCP and supply-chain incidents were reported in 2026, but only by aggregators. — *Weak* [W8][W16]
- Capacity and price risk: few GPUs per POP at distributed sites; per-model price volatility and complex usage billing. — *Weak* [W12][W14]
- Maturity risk: preview and beta labels, no GA date or pricing, and undated plans (microVM, long-running stateful Sandbox components). — *Strong* [S4][S6]
- Resource ceilings: 20-128 MiB memory, 128 MiB bundle cap and 20 deploys per account per hour (not increasable) rule out hosting models in Functions. Scale limits: 50 functions per account, 10,000 subrequests per minute per Function, KV 50 writes/s, no managed PostgreSQL or Redis yet. — *Strong* [S2][S5]
- Footprint gap: Functions runs in 25+ Akamai Cloud regions while EdgeWorkers and AI Grid cite thousands of locations. Only the HTTP trigger is supported, and Cron jobs are not guaranteed on time. — *Strong* [S2][S5][S6][S8]
- Documentation inconsistencies on inference placement and default wall time need resolving before the idea relies on either (see §5). — *Moderate* [S2][S3][S5]
- Security: the PoC disabled side-channel mitigations because all code was Akamai-owned. Third-party workloads (customer containers, Functions, agent code) require mitigations on. Their throughput cost is unmeasured, so +35%/+65% may not hold on a mixed-tenant node. — *Strong* (stated by authors) [S12]
- Security and compliance: production hypervisor is undecided (maintained open-source KVM or licensed vendor; Proxmox vs Edera vs Kata), needs compliance review, and a way to see and validate co-located tenant traffic must still be built. IL5/IL6 is an aim, not a finding. — *Strong* [S12][S13]
- Stability: protecting delivery from volatile third-party compute workloads and avoiding Sev 1 incidents is a stated goal, but no fault-isolation or noisy-neighbor test is reported. — *Strong* (absence) [S13][S12]
- Operations: network operations (install, delete, block-list, recover, scorch) need hypervisor integration; hypervisor health needs separate monitoring; extra IPs per VM; disk capacity and flit calculation need rework (NVMe IOPS not modelled); mixed VM shapes need heterogeneous regions; smaller VMs have less spike headroom. — *Strong* [S12]
- Measurement quality: Ferret baseline is a non-production binary; VM runs use faster CPUs and NVMe vs X8 SSD; tests cover HOC-hit and one MIDO profile; tuning was minimal; some document inconsistencies (RAM, drive counts, P99 vs P99.5). — *Strong* (observed) [S12]
- Business: the cost case rests on rps per server, not a cost model; "-5% YoY" and "$1.6B" figures are stated without source. — *Moderate* [S13]
- Fit gap: no document explains how Wasm Functions or containers would sit on a Proxmox/KVM node, or how Akamai Inference (possibly GPU-backed) would be hosted. — *Strong* (gap) [S12][S13]
- Unknowns: customer case studies, latency percentiles, Akamai pricing, regulatory requirements for in-region inference, Functions region list, Gartner reprint content (see §5).

### NEXT-1 · Next › Next Experiments
- [PM] Cheapest next step (NEXT-1.1): Candidate experiment 1: Deploy a VM on few Edge servers and install Akamai Functions on them. Have internal Akamai Functions based applications use them to measure end-to-end latency, performance and related security. Candidate experiment 2: deploy a sample agent to the Sandbox with an OpenAI-compatible model and Akamai Inference (Beta) to measure end-to-end latency and step duration against the Standard and Extended tiers. In parallel, compare the current Sandbox limits, Inference (Beta) terms and pricing. [S4][S5]
- [PM] Who (NEXT-1.2): Potential built Teams: Edge Servers, Akamai Functions, STG, Mapper. By-when and the result that would change the decision were not stated.
- Candidate experiments (Inference): deploy a sample agent to the Sandbox with an OpenAI-compatible model and Akamai Inference (Beta) to measure end-to-end latency and step duration against Standard and Extended tiers; ask the account team for Sandbox limits, Inference (Beta) terms and pricing. (Experiment 2 above matches this.) — *Weak* [S4][S5]
- Obtain the full "State of AI Inference 2026" report (method, n, respondent profile) and the Gartner reprint via authenticated access or a PM-supplied copy in `references/`, then re-run references research. — *Weak* [S10][S11]
- Gaps in [S12][S13] suggest (Inference) for PM experiment 1: (1) run Ghost VMs alongside a Spin/Wasm Functions workload and an MCS container on one Caribou/Ferret node with side-channel mitigations ON, measuring delivery TTFB P99/P99.5 and tenant throughput; (2) repeat the VM vs bare-metal comparison on identical hardware and after tuning; (3) run noisy-neighbor and hostile-tenant isolation tests; (4) test inference on a CPU-only node and decide whether a GPU-bearing edge SKU is needed; (5) build the COGS model behind the 10% target. — *Weak* (proposals) [S12][S13]
- Request the linked material: detailed test doc, Grafana dashboards, Edge Compute Strategy (ASAP), Kata vs Edera summary. — *Moderate* [S12][S13]

### NEXT-2 · Next › Recommendation
- [PM] Recommendation (NEXT-2.1): Pursue. Recorded as the PM's recommendation and decision.
- The docs support only a "validate before committing" stance because key products are in preview or beta. — *Weak* [S4]
- Internal evidence supports the viability of virtualizing the delivery edge server (parity, matching server-side latency, higher aggregate throughput on large servers). It does not yet support hosting Functions or Inference on edge servers. Inference: the logical next gate is a mixed-tenant PoC with mitigations on. — *Weak* (Inference) [S12][S13]

## 5. Open questions & gaps
- Snapshot fields still open: one-line problem (the supporting survey evidence is Weak, vendor-run [M9][M12][S11]), idea name, Sponsor (HDR-1.2 was submitted as "TBD", a placeholder, so nothing is recorded and the field stays open). Resolved by PM: owner, document status, date. v6 extended only Known constraints (proposed [S12][S13]); no PM value changed.
- PROOF-1.1 and PROOF-1.2 were submitted as PM text but match the draft's candidate hypotheses word for word. The PM's own riskiest assumptions (customer, value, feasibility) are still open. Need PM confirmation or rewrite.
- NEXT-1.2: by-when and the result that would change the decision are still unstated (only teams named). NEXT-2.1 "Pursue" is recorded, but rationale and conditions are not given.
- NEED-2.2: the using role (as opposed to the buying role) was not stated.
- PM idea (VMs on Edge servers hosting Functions, Akamai Inference and local LLMs with attached storage) is supported only partly. VM feasibility for Ghost on edge servers is evidenced [S12][S13]; hosting Functions (Wasm) and Inference in those VMs is not. Docs show Functions in 25+ cloud regions and inference outside Functions [S3][S6]. Is this roadmap, a new product, or an internal pilot? What VM resources (storage, GPU) are available on Edge servers? The PoC hardware is CPU and NVMe only [S12][S13].
- Is there any data for co-location of Ghost with MCS and Fermyon Functions on one node (CPU contention, delivery latency impact, Sev 1 risk, isolation with mitigations on)? [S13] claims it in one sentence; [S12] shows none. Matters for PROOF-2, PROOF-3 and PM experiment 1.
- What is the throughput cost of enabling side-channel mitigations (needed for third-party tenants, off in the PoC)? [S12]
- What is the real virtualization overhead on identical hardware (same cores, same drives), and how does it change after hypervisor tuning? Which hypervisor goes to production (KVM vs licensed vendor, Proxmox vs Edera vs Kata) and with what compliance, support and cost? [S12][S13]
- How would Functions (Wasm/Spin) and MCS be scheduled on a Ghost-hosting node (separate VMs, containers alongside, shared hypervisor), and who controls the resource split when delivery spikes? Is a noisy-neighbor test planned? [S13][S12]
- How would Akamai Inference run on edge servers, and does it need a GPU-bearing SKU? Neither [S12] nor [S13] covers inference. [S4]
- What is the COGS model behind the "mathematical path" to the 10% target, and what are the rollout scope (regions, IPs, hardware, "no-VIP regions first")? [S13][S12]
- Exact dates and authors of [S12] and [S13] (not stated), and can the linked sub-documents (detailed tests, Grafana, Edge Compute Strategy, Kata vs Edera summary) be supplied? Is the IL5/IL6 aim funded or committed? [S12][S13]
- PM stated 4,350+ locations, 130+ countries, 1,000+ Tbps and the Fermyon acquisition (Dec 2025) without sources. The collected sources say 4,400+ locations [W2][M1]. Needs citations or reconciliation.
- UNVERIFIED / CONFLICTING (Weak): the claim "64% need sub-250 ms" (v3, cited [M9]). [S11] gives 64% for dynamic routing/fallback and no percentage for the 250 ms target. The 77% lack-unit-cost-tracking figure does match. Where does the 64% sub-250 ms figure come from, and are [M9] and [S11] the same survey? The source of the n=200 figure also cannot be verified from [S11]. Obtain the full paper (method, n, respondent profile, dates). [S11][M9]
- Does the Akamai paper show independent (non-Akamai) validation of the 60%, 64% and 77% figures? Not on the landing view. [S11]
- What does the Gartner reprint [S10] say? It returned 403. Needs authenticated access or a PM-supplied copy in `references/`. Matters for independent analyst support of edge inference demand. [S10]
- No named, quantified customer case for CDN-edge inference. Which workloads run at the edge today, and at what volume? [M1][W2][S3]
- No sizing for CDN/edge-network inference as a segment. Check paywalled Gartner, IDC, Omdia and Forrester coverage. [M4][M13]
- No published latency percentiles (p50/p95 time-to-first-token) or measured cost per token for Akamai, Cloudflare or Fastly. [W12][W14]
- Akamai pricing and packaging are unknown (internal, PM input), including Functions, Sandbox and Inference (Beta). Compare with Cloudflare Neuron pricing [M2] and hyperscaler GPU rental. [S6]
- What exactly is Akamai Inference (Beta): models, GPU locations, APIs, pricing, eligibility? The Sandbox page only links to it. [S4]
- How do Functions, Sandbox, Inference Cloud and AI Grid fit as one architecture? The docs do not say; [S13] mentions only an "AI-Grid future". [S1][S4][W2][S13]
- Are Functions and Sandbox GA, and what are cold-start figures? [S6]
- Is the Standard tier (20 MiB, 500 ms CPU) enough for the agent and orchestration logic the idea targets? Sandbox CPU and memory values are unstated. [S4][S5]
- Which Functions regions exist, and do they meet in-region and sovereignty needs? [S6]
- AWS, Google and Azure edge pricing and GPU availability were not collected. [M5][M14]
- Primary sources not read: Akamai surveys (full report), Google/Omdia PDF, Gartner releases (403, including [S10]), HUMAN Security (403), Fastly releases. Edge-specific analyst claims need primary access. [M9][M11][W3][W18][S10]
- Not covered: Akamai vs Cloudflare benchmarks, per-vendor security and compliance features, and other competitors (Vercel, Netlify, Fly.io, Lumen, Equinix, telco edge).
- Which regulations require in-region inference, and do buyers treat CDN edge as meeting them? [W19]
- Which agentic use cases need the edge rather than centralized orchestration? Current evidence is vendor material. [M6]
- Conflicts (references research):
  - Inference on Functions: [S2] lists "AI inference" and "AI inference endpoints" as Functions workloads, while [S3] says "inference itself runs outside of functions". Reading (Inference): Functions hosts the endpoint and calling logic, not the model. The same tension exists with the "Akamai Functions" claim in [W2], which lists it in the inference stack. Needs PM or Akamai confirmation.
  - Wall time: [S2] says "30 seconds default, extendable" while [S5] gives Standard 15 s and Extended 30 s. Likely a tier-naming difference. [S5] (the Quotas page) governs until confirmed.
  - Footprint: Functions runs in 25+ Akamai Cloud regions [S6], EdgeWorkers on all edge locations [S2], and AI Grid cites 4,400+ locations [W2][M1]. These are different layers, and "edge" for Functions means cloud regions. Positioning as "CDN-edge inference" must say which layer.
  - Target vs current state (v6): [S13] plans Functions on edge servers (FF/ESSL) as a future vision, while [S6] shows Functions in 25+ Akamai Cloud regions today. A roadmap gap, not an error. The PM idea (VMs on edge servers hosting Functions and Inference) is therefore only partly supported: VM feasibility for Ghost yes; Functions/Inference hosting unevidenced. [S6][S12][S13]
  - Limits: [S4] says Sandbox CPU and memory limits exist but gives no values, and [S5] gives Functions limits only.
  - Survey figure: "64% need sub-250 ms" [M9] vs [S11] (64% = dynamic routing/fallback; no percentage for 250 ms). Treated as unverified (Weak). 77% unit-cost tracking matches in both.
- Conflicts (market and internet): top buying criterion is privacy/sovereignty first (Cloudian 53%) vs latency first (blog framework) [M12][M16]. Sub-250 ms need is reported as 80% (global-scale organizations) vs 48.8% (API-first) [M9]; the earlier "64%" figure is disputed (see above). Cloudflare pricing figures from third parties conflict. The first-party table [M2] governs over [W12][M16]. "Edge AI" in analyst forecasts means devices and sites, whereas Akamai means CDN-edge GPUs [W5][W2]. Bot share: 57.5% automated vs about 1.7% AI-specific [W18][W6].

## 6. Source inventory
| Tag | Source | Type | One-line summary |
|---|---|---|---|
| S1 | Akamai Functions: Welcome (TechDocs) | First-party docs | Wasm serverless PaaS overview, features, preview labels |
| S2 | Akamai Functions and EdgeWorkers Comparison | First-party docs | Layer comparison table, data stores; lists AI inference as a Functions use |
| S3 | Akamai Functions and EdgeWorkers Use Cases (2026-08-19) | First-party docs | Illustrative scenarios; "inference itself runs outside of functions" |
| S4 | Akamai Agent Sandbox, Tech Preview (2026-11-20) | First-party docs | Deny-by-default Wasm sandbox for agent code; Inference (Beta) mention only |
| S5 | Akamai Functions Quotas and Limits | First-party docs | All numeric limits (CPU, memory, wall time, bundle, KV) |
| S6 | Akamai Functions FAQ | First-party docs | 25+ regions, accounts; silent on pricing, GA, cold starts |
| S7 | WebAssembly Language Support Matrix | First-party docs | Language, WASI and Spin SDK support |
| S8 | HTTP Trigger Reference (2026-10-08) | First-party docs | Only the http trigger is supported |
| S9 | Integrate with Property Manager | First-party docs | Functions as Property origin tutorial |
| S10 | Gartner reprint (id 00ThR00000XVQrYUAX; title unknown) | Analyst reprint (third-party) | UNREADABLE: HTTP 403. No content read; no evidence drawn |
| S11 | The State of AI Inference 2026 (Akamai research paper) | Vendor research paper | Landing/summary view only; 60% proximity critical, 64% dynamic routing/fallback, 77% lack unit-cost tracking; no method, n or dates; likely same paper as [M9] |
| S12 | Edge Server in a VM - Analysis and Results (references/Edge Server in a VM - Analysis and Results.pdf) | Internal Akamai PoC report (11 pp, undated) | Ghost-in-VM on Proxmox/KVM, Caribou/Ferret/X8 benchmarks: parity, +35%/+65% throughput, mitigations off, trade-offs; Ghost only, no Functions/Inference |
| S13 | Ghost-in-a-Shell: Edge Server Multi-Tenancy PoC (references/Ghost-in-a-Shell _ Edge Server Multi-Tenancy PoC.pdf) | Internal Akamai strategy and PoC summary (8 pp, undated, no author) | Motive (cost, convergence, 10% efficiency), vision of Ghost + MCS + Functions on one node; one-sentence co-location claim, no data |
| M1 | Akamai AI Grid press release (2026-03-16) | Vendor press release | Orchestration across 4,400+ locations, $200M GPU deal, verticals; no prices or customers |
| M2 | Cloudflare Workers AI Pricing (modified 2026-11-18) | Vendor pricing docs | Neuron and per-token prices; free tier; only public benchmark |
| M3 | Fastly for AI | Vendor product page | Semantic cache, AI Firewall, runtime control; no inference hosting |
| M4 | Grand View Research Edge AI report (2026-06) | Analyst summary | $30.0B (2026e), 21.7% CAGR, hardware 51.8% |
| M5 | AWS Prescriptive Guidance, edge AI | Vendor docs | Tiered: light edge logic, heavy inference in core |
| M6 | Cloudflare Agents Week 2026 recap (Apr) | Vendor blog | Agent platform launches; vendor claims |
| M7 | Akamai Inference Cloud 8-K exhibit (2025-10-28) | Press release / SEC | Launch; seen via search summary |
| M8 | Fastly AI Accelerator launch (2024-06-13) | Press | Semantic cache add-on; older than 2 years |
| M9 | Akamai State of AI Inference 2026 and related survey | Vendor surveys | Latency and unit-economics stats, n=200 each; summaries only; "64% sub-250 ms" not confirmed by [S11] |
| M10 | Cloudflare Q3 2026 earnings coverage | Press / transcript | Revenue +39%, agentic workloads; no inference breakout |
| M11 | Google Cloud / Omdia Edge AI Strategy Landscape 2026 | Analyst report | Snippet only; PDF fetch failed |
| M12 | Cloudian 2026 Enterprise AI Infrastructure Survey | Vendor survey | Privacy 53%, latency 43%, TCO 40%; n=203 |
| M13 | GM Insights, Fortune BI, Mordor, IDC (secondary) | Analyst summaries | Edge AI size $25-47B for 2026; definitions differ |
| M14 | Google Distributed Cloud and Azure Local coverage | Secondary press | Sovereign on-prem and air-gapped stacks; maturity unconfirmed |
| M15 | Third-party AWS edge comparisons | Blogs | Latency and limits not verified against AWS docs |
| M16 | Third-party Workers AI reviews and decision frameworks | Blogs | Opinion and secondhand; IDC 2030 figure unverified |
| W1 | Akamai Inference Cloud launch (2025-10-28) | Vendor press release | Blackwell GPUs, 4,200+ locations, 20 initial GPU sites |
| W2 | Akamai AI Grid launch (2026-03-16) | Vendor press release | 4,400+ locations, $200M deal, no customers or pricing |
| W3 | Gartner: 1T-parameter inference 90% cheaper by 2030 (2026-03-25) | Analyst press release | Search summary only (403) |
| W4 | TechTimes on Gartner: inference beats training (2026-08-11) | News | $23.3B vs $19B; 5–30x tokens per agent task |
| W5 | IT Magazine: inferencing moving to network edge (2026-09-14) | Trade article | Gartner and IDC edge forecasts; edge means devices and sites |
| W6 | Help Net Security on DataDome Q3 2026 (2026-10-19) | News / vendor data | Agent traffic +41.5% QoQ; identity spoofing issues |
| W7 | wpnews relaying Forkast on Fastly AI Firewall (2026-09-21) | News aggregator | Edge as governance layer; no primary Fastly release |
| W8 | NeuralTrust State of AI Agent Security 2026 | Vendor survey blog | CISO concerns; no method; inconsistent figures |
| W9 | arXiv 2602.22525, edge agent attack surface | Academic paper | Silent cloud fallback; small IoT testbed |
| W10 | Cloudflare Agents Week recap (Aug 2026) | Vendor blog | Workers AI and AI Gateway unified |
| W11 | HN thread on Fly.io GPU retrospective (2025-02) | Community | Developers want API access, not GPUs; old |
| W12 | Cloudflare Workers AI pricing aggregators (costbench and others) | Third-party aggregator | Pricing and hidden-cost view; not first-party; verify |
| W13 | xergioalex Agents Week blog | Third-party blog | Infire, Kimi K2.5, Unweight claims |
| W14 | HN Workers AI launch thread (2023-09) | Community | Developer pain points; over 2 years old |
| W15 | 5g6gacademy MEC platform comparison | Third-party blog | Hyperscaler edge footprint tied to telco and on-prem |
| W16 | host0.ai agent security incidents | Aggregator blog | MCP incident list; unverified |
| W17 | Fastly financial coverage (Futuriom and others) | News / investor | Q4 2025 revenue; some auto-generated |
| W18 | HUMAN Security 2026 AI traffic benchmark | Vendor report | Search summary only (403) |
| W19 | Kiteworks and related agent governance guides | Vendor blogs | Sovereignty and prompt-injection framing |
| W20 | wpnews / DZone edge AI relays of IDC and Gartner | Secondary articles | Governance claims unverified |
| W21 | Akamai Cloud coverage (itbrief, Constellation) | Trade press | GPU rental by the hour, up to 8-GPU clusters |
| W22 | DataDome AI traffic trends | Vendor report | Agent spoofing +45% Feb-Jul 2026 |

## 7. Change log
- v1 (2026-12-03): Project initialized.
- v2 (2026-12-03, /project-research AI_at_the_Edge --market --internet): 62 facts added across 5 sections (IDEA-2, NEED-1, NEED-2, PROOF-2, PROOF-3); Snapshot fields filled: Target customer segment, Related product / program, Known constraints (all proposed); questions resolved: none.
- v3 (2026-12-03, /project-research AI_at_the_Edge --references): 32 facts added across 8 sections (IDEA-1, IDEA-2, NEED-1, NEED-2, PROOF-1, PROOF-2, PROOF-3, NEXT-1, NEXT-2); Snapshot fields filled: Related product / program and Known constraints extended (proposed [S#]); questions resolved: none (3 conflicts flagged: inference on Functions, wall-time default, footprint).
- v4 (2026-12-08, /project-research AI_at_the_Edge --references): 13 facts added across 7 sections (IDEA-1, IDEA-2, NEED-1, NEED-2, PROOF-1, PROOF-2, PROOF-3, NEXT-1); Snapshot fields filled: Known constraints extended (proposed [S10][S11]); questions resolved: none. Correction: v3 claim "64% need sub-250 ms" [M9] is not confirmed by [S11] (64% = dynamic routing/fallback) and is now marked Weak, unverified/conflicting in §2, §4 and §5; the 77% figure matches; n=200 cannot be verified from [S11]. [S10] unreadable (403), no evidence drawn.
- v5 (2026-12-08, /project-scope AI_at_the_Edge (saved PM answers)): 14 PM answers recorded (15 queued; HDR-1.2 "TBD" is a placeholder and not recorded) across 6 §4 sections (IDEA-1, IDEA-2, NEED-2, PROOF-1, NEXT-1, NEXT-2) plus the §1 Snapshot (HDR-1.1, 1.3, 1.4, 1.5, 1.6; no §4 block exists for HDR-1); Snapshot fields filled: Idea owner, Document status, Date (PM), Target customer segment and Related product / program now [PM]; Sponsor, Idea name and One-line problem remain open; questions resolved: HDR-1.1, 1.3, 1.4, 1.5, 1.6, IDEA-1.1, IDEA-1.2, IDEA-2.2, NEED-2.2, NEXT-1.1, NEXT-1.2, NEXT-2.1; PROOF-1.1 and PROOF-1.2 recorded but flagged as unchanged candidates. No new research; v4 content and the unverified "64% sub-250 ms" correction kept.
- v6 (2026-12-08, /project-research AI_at_the_Edge --references): about 40 facts added across 8 sections (IDEA-1, IDEA-2, NEED-1, NEED-2, PROOF-1, PROOF-2, PROOF-3, NEXT-1, NEXT-2) from new internal sources [S12][S13], plus 2 §2 key facts; Snapshot fields filled: Known constraints extended (proposed [S12][S13]); no PM value changed; questions resolved: none (new: Functions/Inference hosting in VMs unevidenced, mitigation cost, hypervisor choice, noisy-neighbor test, co-location data). Conflict flagged: [S13] target-state Functions on edge servers vs [S6] 25+ cloud regions today; PM idea only partly supported.
