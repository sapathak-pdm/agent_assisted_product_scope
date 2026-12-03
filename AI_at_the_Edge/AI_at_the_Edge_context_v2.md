# PROJECT CONTEXT: AI_at_the_Edge
_Version: v2 · Created: 2026-12-03 by /project-research AI_at_the_Edge --market --internet · Based on: v1 · Research used: references –, market v1, internet v1_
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
| Target customer segment | Enterprises serving AI globally in gaming, financial services, media and retail, plus AI-native developers (proposed [M1][M10][W2]) |
| Idea owner | |
| Sponsor | |
| Document status | Draft / Final |
| Date | |
| Related product / program | Akamai Inference Cloud (Oct 2025) and AI Grid (Mar 2026) (proposed [W1][W2]) |
| Known constraints | Frontier and large-model work stays centralized, per Akamai itself (proposed [M1][W2]); the CDN-edge inference segment is unsized (see §5) |

## 2. Key facts (top 10, cited)
- Akamai already has an offer: Inference Cloud (Oct 2025) and AI Grid (Mar 2026) across 4,400+ locations, with NVIDIA Blackwell GPUs. It is by request only, with no named customers and no published price. — *Strong* [W1][W2][M1]
- The only disclosed commercial proof is a $200M, four-year GPU cluster agreement with an unnamed provider. — *Moderate* [M1][W2]
- Gartner: inference spend passes training in 2026 ($23.3B vs $19B) and is 59% of AI-optimized IaaS in 2027. — *Moderate* [W4]
- Agentic tasks use 5–30x more tokens than a chatbot query, so cost control matters as much as latency. — *Moderate* [W3][W4]
- Cloudflare is the closest like-for-like competitor (edge network, serverless GPU inference, agent platform) and the only one with public per-token pricing: $0.011 per 1,000 Neurons above 10,000/day free. — *Strong* (pricing) [M2]; *Moderate* (positioning) [M6]
- Cloudflare Q3 2026 revenue was $782.5M (+39%), with agentic workloads credited. Inference revenue is not disclosed. — *Moderate* [M10]
- Fastly positions the edge as a control layer (AI Firewall, Runtime Control, semantic cache) and does not host inference. — *Moderate* [M3][M8]; *Weak* [W7]
- Akamai's surveys: 64% need sub-250 ms and 77% lack inference unit-economics tracking (n=200, vendor-run). — *Weak* [M9]
- Analyst "edge AI" forecasts (Gartner >2/3 of enterprises by 2029; IDC half of inference at edge by 2030) mostly mean devices and sites, not CDN POPs. Edge AI market is about $30B (2026e), mostly hardware, and CDN-edge inference is unsized. — *Moderate* [M4][W5]; *Weak* [M13]
- Security and sovereignty are the main buyer concerns. A test showed an edge-local agent silently falling back to a cloud API. — *Moderate* [W9]; *Weak* [W8][W19]

## 3. PM decisions & clarifications
<!-- [PM] YYYY-MM-DD: decision. These override conflicting sources. -->
- None yet.

## 4. Idea evidence (by template section)
<!-- One block per template section (IDs match the idea question index: pm.py questions AI_at_the_Edge). Facts only, cited, with strength (Strong/Moderate/Weak).
     Write "- No evidence yet." when nothing is known. The idea-brief writer may only use what is written here. -->

### IDEA-1 · Idea › Idea Statement
- No evidence yet.

### IDEA-2 · Idea › Differentiation
- Cloudflare is the nearest competitor: edge network, serverless GPU inference, agent platform (Durable Objects, Sandboxes, Agents SDK) and public per-token pricing. Workers AI and AI Gateway were unified in Aug 2026. — *Moderate* [M2][M6]; *Strong* (recap, first-party) [W10]
- Fastly does not host inference. It competes on semantic caching, AI Firewall and cost control for third-party LLM calls. — *Moderate* [M3][M8]; *Weak* [W7]
- AWS keeps edge AI to lightweight logic (Lambda@Edge) and heavy inference in the cloud core. GPU-capable edge (Local Zones, Wavelength) is separate. — *Moderate* [M5]; latency figures *Weak* [M15]
- Google and Azure address sovereignty through on-prem and air-gapped stacks, not CDN-edge inference. — *Weak* [M14][W15]
- Akamai's claims: 4,400+ locations, request-level orchestration across edge, regional and core, semantic caching, Akamai Functions (Wasm) and EdgeWorkers, Blackwell GPUs. No customers named, no prices. — *Strong* (first-party, claims unverified) [W1][W2]; *Moderate* [M1][M7]
- Akamai says centralized infrastructure remains best for training and frontier models, and the grid extends inference outward. — *Strong* [W2]
- Inference: possible differentiators are footprint scale, one provider across edge and core, built-in security and governance, and transparent pricing (only Cloudflare publishes prices). — *Weak* [M1][M2][M3]
- Inference: sovereignty buyers could be served by in-region CDN-edge inference without customer-owned hardware. Needs validation. — *Weak* [M12][M14]

### NEED-1 · Need › Problem / Opportunity
- Inference spend passes training in 2026 and is distributed and latency-sensitive. — *Moderate* [W4]
- Agentic tasks use 5–30x more tokens than a chat query, so cost per task rises even as per-token cost falls (Gartner: 1T-parameter inference more than 90% cheaper by 2030). — *Moderate* [W3][W4]
- Buyers report peak latency misses (50%) and weak unit-economics visibility (77%; 88.4% in a different sample). — *Weak* (Akamai surveys) [M9]
- More than 40% say cloud AI spend exceeds projections. — *Moderate* (vendor-sponsored, n=203) [M12]
- Edge AI use at about 10% of enterprises in 2025 and above two-thirds by 2029 (Gartner). The forecast covers edge broadly, not CDN edge. — *Moderate* [W5]
- Edge AI market is about $30B (2026e), 21.7% CAGR, 51.8% hardware. The CDN-edge inference segment is unsized. — *Moderate* [M4]; *Weak* [M13]
- Agent and bot traffic is growing (DataDome: +41.5% QoQ to about 25B requests; 99.3% of sampled Muse requests came from cloud and CDN infrastructure), creating a need for agent identity and policy at the CDN layer. — *Moderate* [W6]
- Agentic traffic is cited as a growth driver by Cloudflare management and Fastly. — *Moderate* [M10]; *Weak* [M3]
- Caution: "bots exceed humans" covers all automation. AI-specific requests were about 1.7% of DataDome customer traffic. — *Moderate* [W6]; *Weak* [W18]
- Opportunity framing: the edge as a control and cost layer (caching, routing, token budgets, AI firewall) as well as a place to run models. — *Weak* [W2][W7][W10]
- Only 29% of CISOs report comprehensive agent controls (vendor survey). — *Weak* [W8]

### NEED-2 · Need › Target Customer
- Akamai's stated verticals: gaming (NPCs, sub-50 ms inference), financial services (personalization, fraud), media (transcoding, dubbing), retail (in-store AI), physical AI. No named customers. — *Moderate* [M1][W1][W2]
- Developers and AI-native companies lead Cloudflare's segment (an AI company signed an $11M one-year Workers contract). — *Moderate* [M10]
- Regulated, sovereignty-driven buyers (government, finance, healthcare) are the target of Google and Azure on-prem stacks. Buyers with residency pressure, notably in Europe, care where inference runs. — *Weak* [M14][W5][W19]
- Organizations scaling AI globally are most likely to need sub-250 ms (80% vs 48.8% of API-first). — *Weak* [M9]
- Developers prefer API-level access to GPU rental. Production teams move to dedicated hosts when catalog or latency limits bite. — *Weak* [W11][W12]
- A $200M, four-year multi-thousand-GPU agreement shows at least one large buyer of dedicated capacity (unnamed). — *Moderate* [M1][W2]
- Top buying criteria in a vendor survey: privacy and sovereignty 53%, latency 43%, TCO 40%. Sources disagree on the ranking (see §5). — *Moderate* [M12]

### PROOF-1 · Proof › Hypotheses
- No evidence yet.

### PROOF-2 · Proof › Early Evidence
- Akamai launched Inference Cloud (Oct 2025, 20 initial GPU locations) and AI Grid (Mar 2026). The $200M cluster agreement is the only disclosed commercial proof, with no quantified latency or cost results, named customers or pricing. — *Strong* (that evidence is thin) [W1][W2]; *Moderate* [M1]
- Cloudflare Q3 2026: revenue $782.5M (+39%), raised guidance, agentic workloads cited, inference revenue undisclosed. — *Moderate* [M10]
- Fastly Q4 2025 revenue $172.6M (+23%), with market enthusiasm tied to agent-governance launches. — *Weak* [W17][W7]
- Demand surveys: Akamai n=200 (x2), Cloudian n=203, Google/Omdia (n unconfirmed). All are vendor-linked. — *Weak* [M9][M11][M12]
- Pricing reference: Cloudflare Llama 3.1 8B FP8 Fast at $0.045 in / $0.384 out per million tokens. Rates can change quickly (one model +140% from Dec 1, 2026). — *Strong* [M2]; *Weak* [W12]
- Developer evidence of edge inference limits: variable first-token latency, limited catalog, no published p50/p95. — *Weak* [W14][W12]
- Gaming "sub-50 ms inference" is Akamai's only quantified latency claim. — *Weak* [W2]
- Gap: no independent customer proof of paid CDN-edge inference adoption. No named customer case was found in either research run. — *Strong* (absence) [W2]; see §5.

### PROOF-3 · Proof › Risks & Unknowns
- Hardware-heavy definitions inflate "edge AI" size. The CDN-edge inference segment is likely much smaller and unsized. — *Moderate* [M4]; *Weak* [M13]
- Frontier and large models stay centralized, which caps the edge-inference share. — *Strong* [W2]; *Moderate* [M1]
- Competitive: Cloudflare leads developer mindshare and the platform bundle. Fastly offers control without GPU capex. Hyperscalers hold enterprise on-prem and telco edge. — *Moderate* [M6][M10]; *Weak* [W7][W15]
- Semantic caching and gateways can cut cloud LLM costs without edge GPUs, reducing the need for edge inference. — *Weak* [M3]
- Many enterprise use cases tolerate 250-500 ms, and sub-millisecond edge AI may not pay back in ROI. — *Weak* [M9][M16]
- Vendor-sourced demand data (Akamai, Fastly, Cloudflare, Cloudian) may overstate demand. — *Weak* [M3][M9][M12]
- Silent cloud fallback can break edge sovereignty, and resource exhaustion could induce it. — *Moderate* [W9]
- Agent identity spoofing and undeclared agentic browsers evade crawler-name controls (spoofing +45% Feb-Jul 2026). — *Moderate* [W6]; *Weak* [W22]
- Prompt injection and data leakage are the top agent risks. MCP and supply-chain incidents were reported in 2026, but only by aggregators. — *Weak* [W8][W16]
- Capacity and price risk: few GPUs per POP at distributed sites; per-model price volatility and complex usage billing. — *Weak* [W12][W14]
- Unknowns: customer case studies, latency percentiles, Akamai pricing, regulatory requirements for in-region inference (see §5).

### NEXT-1 · Next › Next Experiments
- No evidence yet.

### NEXT-2 · Next › Recommendation
- No evidence yet.

## 5. Open questions & gaps
- Snapshot fields not filled: one-line problem (the supporting survey evidence is Weak, vendor-run [M9][M12]), idea name, owner, sponsor, status, date.
- No named, quantified customer case for CDN-edge inference. Which workloads run at the edge today, and at what volume? [M1][W2]
- No sizing for CDN/edge-network inference as a segment. Check paywalled Gartner, IDC, Omdia and Forrester coverage. [M4][M13]
- No published latency percentiles (p50/p95 time-to-first-token) or measured cost per token for Akamai, Cloudflare or Fastly. [W12][W14]
- Akamai pricing and packaging are unknown (internal, PM input). Compare with Cloudflare Neuron pricing [M2] and hyperscaler GPU rental.
- AWS, Google and Azure edge pricing and GPU availability were not collected. [M5][M14]
- Primary sources not read: Akamai surveys, Google/Omdia PDF, Gartner releases (403), HUMAN Security (403), Fastly releases. Edge-specific analyst claims need primary access. [M9][M11][W3][W18]
- Not covered: Akamai vs Cloudflare benchmarks, per-vendor security and compliance features, and other competitors (Vercel, Netlify, Fly.io, Lumen, Equinix, telco edge).
- Which regulations require in-region inference, and do buyers treat CDN edge as meeting them? [W19]
- Which agentic use cases need the edge rather than centralized orchestration? Current evidence is vendor material. [M6]
- PROOF-1, NEXT-1, NEXT-2 and IDEA-1 have no evidence. Hypotheses, experiments and recommendation need PM input.
- Conflicts: top buying criterion is privacy/sovereignty first (Cloudian 53%) vs latency first (blog framework) [M12][M16]. Sub-250 ms need is 64% vs 80% (different Akamai samples) [M9]. Cloudflare pricing figures from third parties conflict. The first-party table [M2] governs over [W12][M16]. "Edge AI" in analyst forecasts means devices and sites, whereas Akamai means CDN-edge GPUs [W5][W2]. Bot share: 57.5% automated vs about 1.7% AI-specific [W18][W6].

## 6. Source inventory
| Tag | Source | Type | One-line summary |
|---|---|---|---|
| M1 | Akamai AI Grid press release (2026-03-16) | Vendor press release | Orchestration across 4,400+ locations, $200M GPU deal, verticals; no prices or customers |
| M2 | Cloudflare Workers AI Pricing (modified 2026-11-18) | Vendor pricing docs | Neuron and per-token prices; free tier; only public benchmark |
| M3 | Fastly for AI | Vendor product page | Semantic cache, AI Firewall, runtime control; no inference hosting |
| M4 | Grand View Research Edge AI report (2026-06) | Analyst summary | $30.0B (2026e), 21.7% CAGR, hardware 51.8% |
| M5 | AWS Prescriptive Guidance, edge AI | Vendor docs | Tiered: light edge logic, heavy inference in core |
| M6 | Cloudflare Agents Week 2026 recap (Apr) | Vendor blog | Agent platform launches; vendor claims |
| M7 | Akamai Inference Cloud 8-K exhibit (2025-10-28) | Press release / SEC | Launch; seen via search summary |
| M8 | Fastly AI Accelerator launch (2024-06-13) | Press | Semantic cache add-on; older than 2 years |
| M9 | Akamai State of AI Inference 2026 and related survey | Vendor surveys | Latency and unit-economics stats, n=200 each; summaries only |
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
