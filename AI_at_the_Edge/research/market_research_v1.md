# Market Research: AI_at_the_Edge
_Version: v1 · 2026-12-03 · Previous: none · Added: 16 sources · Focus: "AI inference and agentic AI workloads at the CDN and edge network: edge AI platforms and competitors (Cloudflare Workers AI, Fastly, AWS edge, Google, Azure), customer demand and use cases, pricing and packaging, latency and cost drivers, security and compliance concerns, analyst and industry views"_

## 1. Executive summary
- **Competitors are splitting into three models.** Cloudflare runs serverless GPU inference and an agent platform on its own network. Fastly is a control, security and caching layer in front of third-party LLMs, with no model hosting. The hyperscalers keep heavy inference in the cloud core and offer edge compute separately (AWS) or sell sovereign on-prem stacks (Google, Azure). [M2][M3][M5][M6][M14]
- **Akamai already has a position.** It launched Akamai Inference Cloud (Oct 2025) and an NVIDIA AI Grid implementation over 4,400+ edge locations (Mar 2026). It is available only to qualified enterprises, names no customers, and publishes no prices. [M1][M7]
- **Cloudflare is the only vendor with public, per-token, pay-as-you-go edge inference pricing.** It uses "Neurons" at $0.011 per 1,000 above a 10,000/day free allocation. [M2] Cloudflare's Q3 2026 revenue was up 39% and management credited agentic workloads, but it did not break out inference revenue. [M10]
- **Demand evidence points to latency, cost visibility and sovereignty.** The surveys come mostly from vendors or have small samples (about 200 respondents). Akamai's own surveys report 64% needing sub-250 ms and 77% lacking unit-economics tracking. [M9][M11][M12]
- **Market-size figures are broad and definition-dependent.** The "edge AI" market is about $25-47B in 2026 across firms and is mostly hardware. No credible sizing exists for the CDN/edge-network inference segment. [M4][M13]

## 2. Competitor landscape
| Competitor | Offering | Approach | Pricing model | Source |
|---|---|---|---|---|
| Akamai (own company, baseline) | Akamai Inference Cloud (Oct 2025); AI Grid orchestrator (Mar 2026) | Orchestrator routes latency-sensitive requests to edge nodes and heavy work to GPU clusters. Semantic caching, Akamai Functions (Wasm), EdgeWorkers. NVIDIA RTX PRO 6000 Blackwell GPUs. | None published; access by request. Claims "generous egress allowances". | [M1][M7] |
| Cloudflare | Workers AI (serverless GPU inference); AI Gateway; Agents SDK / Project Think; Durable Objects; Sandboxes (GA); MCP architecture; Agent Memory (private beta) | Full developer platform for agents on the edge network. Unified layer to call models from 14+ providers. Custom stack for large models. "Unweight" compression (up to 22% smaller model memory, per Cloudflare). | Neurons: $0.011 per 1,000 above 10,000/day free. Per-token equivalents published: Llama 3.1 8B FP8 Fast $0.045 in / $0.384 out per M tokens; Llama 3.3 70B $0.293 / $2.253; GPT-OSS 120B $0.35 / $0.75. $5/month Workers Paid plan. Enterprise custom. | [M2][M6][M16] |
| Fastly | AI Accelerator (semantic cache, Jun 2024); AI Runtime Control (budget caps, rate limits, failover); AI Firewall; AI Bot Management; MCP Server | Proxy layer in front of LLM APIs. It does not host model inference. Its Compute platform can run lightweight agents. | AI Accelerator is an add-on. No AI-specific prices published; free trial, then sales. | [M3][M8] |
| AWS | Lambda@Edge / CloudFront (network edge); Local Zones and Wavelength (GPU-capable metro and 5G edge); IoT Greengrass (device); Bedrock / SageMaker (cloud core) | Tiered. Network edge runs lightweight AI logic. Heavy inference and agent reasoning stay in the cloud core. | Not researched in v1 (gap). | [M5][M15] |
| Google | Google Distributed Cloud (GDC): Gemini and open models on-prem and at the edge, including air-gapped | Sovereign-AI positioning for governments and regulated enterprises. Google supplies hardware. Maturity unclear (parts in preview). | Not researched (gap). | [M14] |
| Microsoft Azure | Azure Local with Foundry Local (Sovereign Private Cloud); runs disconnected | Customer-owned sites managed via Azure Arc. Large models running fully disconnected reported Feb 2026. | Azure Local priced per physical core (secondary source). | [M14] |

Notes
- Cloudflare is the closest like-for-like competitor: CDN/edge network plus GPU inference plus agent runtime. Evidence: *Moderate* [M2][M6].
- Fastly's approach is cost and control for third-party LLM calls, not edge inference. Evidence: *Moderate*, vendor pages [M3][M8].
- No hyperscaler offers a CDN-edge GPU inference service comparable to Workers AI in the sources reviewed. Evidence: *Weak*, absence of evidence in a limited search [M5][M14].

## 3. Market size & adoption signals
- Edge AI market (Grand View Research, June 2026): $24.9B (2025), $30.0B (2026e), $118.7B (2033), 21.7% CAGR. Hardware is the largest component at 51.8%. Consumer electronics is the largest end use. North America has a 36.0% share. — *Moderate* [M4]
- Other firms (via search summary): GM Insights $25.2B (2025) to $30.9B (2026); Fortune Business Insights $35.6B (2025) to $46.96B (2026) at 32.5% CAGR; Mordor edge AI hardware only about $30.7B (2026). — *Weak* (secondary, definitions differ) [M13]
- IDC edge-computing spending: about $265B (2025) to about $450B (2029). Secondary summaries put edge AI workloads growth near 25% per year. — *Weak* (secondhand) [M13]
- Cloudflare Q3 2026: revenue $782.5M, up 39%; annualized revenue above $3B. Management credits Workers developer platform and agentic workloads. One AI company signed an $11M one-year contract for Workers and is evaluating Workers AI. Inference revenue is not disclosed. — *Moderate* [M10]
- Akamai: a $200M, four-year agreement for a multi-thousand-GPU cluster in a metro-edge data center with an unnamed major technology provider. — *Moderate* (company statement, no name) [M1]
- Fastly claims AI traffic is growing "6.5X faster than human traffic". — *Weak* (vendor claim) [M3]
- Demand-side survey: 50% of deployments miss latency targets at peak (Akamai, n=200). — *Weak* (vendor survey) [M9]

## 4. Pricing & packaging benchmarks
- Cloudflare is the only public per-token benchmark. Prices per million tokens, input / output:
  - Llama 3.2 1B: $0.027 / $0.201
  - Llama 3.1 8B FP8 Fast: $0.045 / $0.384
  - Llama 3.3 70B FP8 Fast: $0.293 / $2.253
  - GPT-OSS 120B: $0.350 / $0.750
  - Some newer models offer a cached-input rate. — *Strong* (first-party pricing page, last modified 2026-11-18) [M2]
- Packaging: a free tier of 10,000 Neurons per day on both Free and Paid plans. The Free plan errors out after the allowance. The Paid plan is $5/month plus usage. Enterprise is custom-quoted for dedicated capacity and SLAs. — *Strong* [M2]
- Third-party sources quote inconsistent per-request Neuron costs. Use the first-party table, not those figures. — *Weak* [M16]
- Fastly: AI Accelerator is sold as an add-on, with budget caps and caching as the cost story. No published price. — *Moderate* [M3][M8]
- Akamai: no price points. The pitch is lower cost per token, faster time-to-first-token, egress allowances and open-source-based infrastructure. — *Moderate* [M1]
- Azure Local is priced per physical core. — *Weak* [M14]
- Gap: AWS and Google edge-inference pricing was not collected. Hyperscaler egress and Lambda@Edge pricing are also missing.

## 5. Buying criteria & analyst view
- **Top criteria in surveys:** data privacy and sovereignty, latency, and TCO. Cloudian (n=203 IT decision-makers, on-prem deployment drivers): privacy and sovereignty 53%, latency 43%, TCO versus cloud 40%. More than 40% say actual cloud AI spend exceeds projections. — *Moderate* (vendor-sponsored, small sample) [M12]
- **Google/Omdia 2026 Edge AI Strategy Landscape:** reports that 42% are moving gen-AI on-prem for confidentiality and digital sovereignty, and that 71% say edge AI TCO is better than expected. The 54% and 79% figures could not be mapped to labels because the extracted text was jumbled, and the PDF fetch failed. — *Weak* (search snippet only) [M11]
- **Akamai "State of AI Inference 2026"** (March 2026, n=200 practitioners):
  - 64% need end-to-end responses under 250 ms for their key use case, and more than 80% need 500 ms or less.
  - 50% of deployments fail to meet those demands at peak.
  - 77% lack consistent unit-economics tracking for inference.
  - 60% say inference closer to users is critical, while 46% remain tied to single-cloud regions.
  - A second Akamai report (n=200) says 80% of organizations scaling AI globally need sub-250 ms, and 88.4% of early-integration teams lack unit-economics visibility.
  - The two reports use different samples, so the numbers are not comparable. Both come from a vendor that sells the solution. — *Weak* (vendor survey, partly secondhand) [M9]
- **Industry views (secondary):** IDC is cited as forecasting that 50% of enterprise AI inference will be processed locally on endpoints or edge nodes by 2030 (not verified at the source). — *Weak* [M16]
- **Framework blogs:** one suggests edge wins on cost above about 10,000 daily requests per endpoint, with a sub-50 ms need and sovereignty constraints. Another ranks the criteria as latency, then sovereignty, then connectivity, then cost. These are opinion pieces. — *Weak* [M16]
- Conflict: sources disagree on whether latency or sovereignty/privacy ranks first (see §8).

## 6. Positioning white space
- Inference: Akamai's differentiator against Cloudflare is the scale of its distributed footprint (4,400+ locations) combined with enterprise-grade security and delivery. This is untested, because Cloudflare's own footprint is not compared here, and Akamai names no customers. [M1][M2]
- Inference: Akamai's orchestration model (edge for latency-sensitive work, GPU clusters for heavy work, semantic caching in between) answers the hyperscalers' tiered story with a single provider across the tiers. [M1][M5]
- Inference: Fastly sells control and cost containment, not hosting. Edge inference plus built-in governance (budget caps, failover, prompt-injection filtering) is an open combination for a vendor that does both. [M3]
- Inference: public pricing is a gap Akamai could use. Only Cloudflare publishes prices, and the survey evidence shows buyers lack unit-economics visibility. Transparent cost-per-token or cost-per-request packaging may be a differentiator. [M2][M9]
- Inference: sovereignty-led buyers are served today by Google and Azure on-prem stacks. A CDN edge with in-region inference could address them without customer-owned hardware. This needs validation. [M12][M14]

## 7. Market risks
- Hardware-heavy definitions inflate "edge AI" size. The CDN edge inference segment is likely much smaller, and no sizing exists. [M4][M13]
- Frontier and large models stay centralized. Akamai itself says centralized infrastructure remains best for training and frontier models. This limits the edge-inference share. [M1]
- Cloudflare's lead with developers and agents (Agents Week, Q3 growth) may set platform expectations before Akamai gains traction. [M6][M10]
- Fastly-style semantic caching and gateways can cut cloud LLM costs without edge GPUs, reducing the need for edge inference. [M3]
- A "latency trap" opinion argues sub-millisecond edge AI often fails to pay back in ROI. Many enterprise use cases tolerate 250-500 ms. [M9][M16]
- Vendor-sourced demand data (Akamai, Fastly, Cloudflare, Cloudian) may overstate demand. [M3][M9][M12]
- Google and Azure sovereign stacks target regulated buyers. Parts are preview, which is a risk for them but also a moving target. [M14]

## 8. Conflicts
- **Sub-250 ms need:** 64% (State of AI Inference, all respondents) versus 80% (infrastructure survey, global-scale organizations). Different samples, both Akamai. [M9]
- **Cost-visibility gap:** 77% lack consistent unit-economics tracking versus 88.4% of early-integration teams. Different samples. [M9]
- **Top buying criterion:** Cloudian puts privacy/sovereignty first (53%) and latency second (43%). One framework blog ranks latency first and cost last. [M12][M16]
- **Cloudflare Neuron costs:** third-party sources give conflicting per-request figures. The first-party table [M2] governs. [M16]
- **Edge AI market size:** $25-47B for 2026 depending on firm and scope. [M4][M13]
- **Fastly capacity stat:** 655 Tbps on one page against 622 Tbps on another. The page footnote dates are also inconsistent. Not material for this project. [M3]

## 9. Open questions & gaps
1. No sizing exists for CDN/edge-network inference as a segment. Needed for NEED-1. Check Gartner, IDC, Omdia and Forrester paywalled coverage.
2. AWS (Lambda@Edge, Local Zones, Wavelength, CloudFront) and Google/Azure edge pricing and GPU availability were not collected.
3. Which named customers, and which use cases, are paying for edge inference today? Akamai names none, and Cloudflare discloses no inference revenue.
4. The Akamai survey reports were not read at the source (summaries only). The Google/Omdia PDF could not be fetched. Both need a direct read.
5. Akamai's own price and packaging plans are unknown. This is internal information for the PM.
6. Not covered: Akamai versus Cloudflare latency or throughput benchmarks, Lambda@Edge limits from AWS's own docs, security and compliance features (prompt-injection defences, data residency) per vendor, and other competitors (Vercel, Netlify, Fly.io, Lumen, Equinix, telco edge).
7. Which agentic use cases need the edge, as opposed to centralized orchestration? Cloudflare's agent runtime is the main evidence, and it is vendor material.

## 10. Source index
| Tag | Title | Type | Location | Date | Notes |
|---|---|---|---|---|---|
| M1 | Akamai Launches AI Grid Intelligent Orchestration for Distributed Inference Across 4,400 Edge Locations | Vendor press release | https://www.akamai.com/newsroom/press-release/akamai-launches-ai-grid-intelligent-orchestration-for-distributed-inference-across-4400-edge-locations | 2026-03-16 | Read in full. Vendor claim. |
| M2 | Workers AI Pricing | Vendor docs (pricing) | https://developers.cloudflare.com/workers-ai/platform/pricing/ | Last modified 2026-11-18 | First-party pricing. |
| M3 | Fastly for AI | Vendor product page | https://www.fastly.com/products/ai | Undated (2026 footnotes) | Vendor marketing; inconsistent footnote dates. |
| M4 | Edge AI Market Size, Share & Forecast Report, 2026-2033 | Analyst report summary | https://www.grandviewresearch.com/industry-analysis/edge-ai-market-report | 2026-06 | Public summary only. |
| M5 | Edge AI and global inference distribution (AWS Prescriptive Guidance) | Vendor docs | https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-serverless/edge-ai.html | Undated | Read in full. |
| M6 | Building the agentic cloud: everything we launched during Agents Week 2026 | Vendor blog | https://blog.cloudflare.com/agents-week-in-review | 2026-04-20 (modified 2026-07-15) | Vendor claims. |
| M7 | Akamai Inference Cloud launch (8-K exhibit and press coverage) | Press release / SEC filing | https://www.sec.gov/Archives/edgar/data/1086222/000108622225000246/ex991-prakamaiinferenceclo.htm | 2025-10-28 | Seen via search summary, not fetched. |
| M8 | Fastly AI Accelerator launch (press release; SiliconANGLE; Light Reading) | Press | https://investors.fastly.com/news-releases/news-release-details/fastly-helps-developers-build-better-internet-new-ai-accelerator | 2024-06-13 | Search summary only. Older than 2 years. |
| M9 | Akamai "State of AI Inference 2026" and "From API-First to Edge Native" surveys (plus Channel Dive, Fierce Network coverage) | Vendor surveys / press | https://www.akamai.com/lp/the-state-of-ai-inference ; https://www.akamai.com/resources/research-paper/2026/architecting-the-path-to-ai-adoption | 2026-03 (survey); press 2026-05/06 | Search summary only. Vendor survey, n=200 each. |
| M10 | Cloudflare Q3 2026 earnings (Converge Digest; Motley Fool transcript) | Press / transcript | https://convergedigest.com/cloudflare-q3-2026-ai-edge-infrastructure-revenue-growth/ ; https://www.fool.com/earnings/call-transcripts/2026/11/06/cloudflare-net-q3-2026-earnings-call-transcript/ | 2026-11-05/06 | Search summary only. |
| M11 | 2026 Edge AI Strategy Landscape (Google Cloud / Omdia) | Analyst report | https://services.google.com/fh/files/misc/2026_edge_ai_strategy_landscape.pdf | 2026 | Fetch failed (file too large). Snippet only; some figures unmapped. |
| M12 | 2026 Enterprise AI Infrastructure Survey (Cloudian) | Vendor survey | https://www.storagenewsletter.com/wp-content/uploads/2026/03/Cloudian-AI-Infrastructure-Survey_Report.pdf | 2026-03 | Search summary only. n=203. |
| M13 | Edge AI market estimates: GM Insights, Fortune Business Insights, Mordor; IDC edge spending via secondary sources | Analyst summaries (secondary) | https://www.gminsights.com/industry-analysis/edge-ai-market ; https://www.fortunebusinessinsights.com/edge-ai-market-107023 | 2026 | Search summary only. IDC and Gartner figures secondhand. |
| M14 | Google Distributed Cloud / Azure Local and Foundry Local coverage (dig.watch; rfp.wiki; others) | Secondary press / comparison sites | https://dig.watch/updates/google-sovereign-ai-distributed-cloud-on-premises ; https://www.rfp.wiki/cloud-computing/edge-computing-platforms/azure-stack-edge/google-distributed-cloud-edge | 2026 | Not vendor docs. Maturity unconfirmed. |
| M15 | Third-party AWS edge comparisons (Techoral; DEV Community) | Blogs | https://techoral.com/aws/aws-wavelength-edge.html ; https://dev.to/dineshgowtham/edge-ai-with-cloudfront-how-to-serve-claude-responses-at-the-edge-using-lambda-web-functions-ggn | 2026 | Latency and limit figures not verified against AWS docs. |
| M16 | Third-party Workers AI reviews and edge-vs-cloud decision frameworks (CODERCOPS, MakerStack, GPUInsights, Stabilarity, HackerNoon, others) | Blogs | https://blog.codercops.com/blog/cloudflare-workers-ai-edge-inference-2026 ; https://gpuinsights.net/edge-ai-vs-cloud-gpu-inference-2026/ ; https://hackernoon.com/the-latency-trap-why-pursuing-sub-millisecond-edge-ai-ruins-product-roi | 2026 | Opinion and secondhand. IDC 2030 figure unverified. |

## 11. Findings by document section
### IDEA-2 Differentiation
- Cloudflare is the nearest competitor: edge network plus serverless GPU inference plus an agent platform (Durable Objects, Sandboxes, Agents SDK) plus public per-token pricing. — *Moderate* [M2][M6]
- Fastly does not host inference. It competes on semantic caching, AI Firewall and cost control for third-party LLM calls. — *Moderate* [M3][M8]
- AWS keeps edge AI to lightweight logic (Lambda@Edge) and keeps heavy inference in the cloud core. GPU-capable edge (Local Zones, Wavelength) is separate. — *Moderate* [M5]; latency figures *Weak* [M15]
- Google and Azure address sovereignty through on-prem and air-gapped stacks, not CDN-edge inference. — *Weak* [M14]
- Akamai's existing claims: 4,400+ locations, an orchestrator that splits edge and core GPU work, semantic caching, NVIDIA Blackwell GPUs. No customers named, no prices. — *Moderate* [M1][M7]
- Inference: possible differentiators are footprint scale, a single provider across edge and core tiers, built-in security, and transparent pricing (see §6). — *Weak* [M1][M2][M3]

### NEED-1 Problem / Opportunity
- Buyers report latency misses at peak (50%) and weak inference unit-economics visibility (77% and 88.4%, different samples). — *Weak* (vendor survey) [M9]
- More than 40% of respondents say cloud AI spend exceeds projections. — *Moderate* (vendor-sponsored survey) [M12]
- Edge AI market is about $30B (2026e) with a 21.7% CAGR (broad definition, mostly hardware). The CDN-edge inference segment is unsized. — *Moderate* [M4]; *Weak* [M13]
- Agentic traffic is cited as a growth driver by Cloudflare management and Fastly. — *Moderate* [M10]; *Weak* [M3]

### NEED-2 Target Customer
- Akamai's stated target verticals: gaming (NPCs, sub-50 ms inference), financial services (personalization, fraud detection), media (real-time transcoding and dubbing), retail (in-store AI). No named customers. — *Moderate* [M1]
- Developers and AI-native companies are Cloudflare's lead segment (an AI company signed an $11M Workers contract). — *Moderate* [M10]
- Sovereignty-driven regulated buyers (government, finance, healthcare) are the target of Google and Azure on-prem stacks. — *Weak* [M14]
- Organizations scaling AI globally are the group most likely to need sub-250 ms (80% versus 48.8% of API-first, per Akamai). — *Weak* [M9]

### PROOF-2 Early Evidence
- Cloudflare Q3 2026: revenue $782.5M (+39%), raised guidance, agentic workloads cited, inference revenue undisclosed. — *Moderate* [M10]
- Akamai $200M four-year GPU cluster agreement with an unnamed provider. — *Moderate* [M1]
- Survey evidence on demand: Akamai n=200 (x2), Cloudian n=203, Google/Omdia (n not confirmed). All vendor-linked. — *Weak* [M9][M11][M12]
- Pricing reference points for hypotheses: Cloudflare Llama 3.1 8B at $0.045 in / $0.384 out per million tokens. — *Strong* [M2]
- Gap: no independent customer proof of paid edge-inference adoption at CDN scale. See §9.

### Snapshot proposals
- One-line problem: Enterprises need AI inference and agent responses within roughly 250-500 ms at global scale, and lack visibility into per-request cost. Running inference at the CDN edge may address both. [M9][M12] (proposal, vendor-sourced)
- Target customer / persona: Enterprises serving AI globally in gaming, financial services, media and retail, and AI-native developers. [M1][M9][M10] (proposal)
- Known constraints: Frontier and large-model work stays centralized, and the edge-inference segment is unsized. [M1][M13] (proposal)
