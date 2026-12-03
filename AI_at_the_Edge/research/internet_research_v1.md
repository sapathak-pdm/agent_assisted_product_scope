# Internet Research: AI at the Edge
_Version: v1 · 2026-12-03 · Previous: none · Added: 18 sources · Focus: "AI inference and agentic AI workloads at the CDN and edge network: edge AI platforms and competitors (Cloudflare Workers AI, Fastly, AWS edge, Google, Azure), customer demand and use cases, pricing and packaging, latency and cost drivers, security and compliance concerns, analyst and industry views"_

Note on method: 10 searches were run. 11 pages were fetched in full or in part (marked "fetched" in the Source index). Several pages returned HTTP 403 (Gartner press release, HUMAN Security, Fierce Network); for those, findings rest on search-result summaries and are marked "search summary" and kept at Moderate or Weak strength.

## 1. Executive summary
- **Demand signal is real but early.** Gartner says AI inference spend passes training for the first time in 2026 ($23.3B vs $19B), and reaches 59% of AI-optimized IaaS in 2027 [W4]. Gartner also says edge AI use is at roughly 10% of enterprises in 2025 and will exceed two-thirds by 2029 [W5].
- **Agents change the economics.** Agentic tasks use 5–30x more tokens than a chatbot query [W4]. That favors cost controls (semantic caching, routing, budget limits) at least as much as raw latency.
- **Competitors split into three models.** (a) Own GPUs at the edge: Akamai (Inference Cloud, AI Grid) [W1][W2]. (b) Own GPUs in a smaller number of POPs plus a platform and gateway: Cloudflare Workers AI and AI Gateway [W10][W12]. (c) Edge as control layer, inference stays in central GPUs: Fastly [W7][W17]. Hyperscalers sell edge via telco and on-prem footprints [W15].
- **The edge is becoming the agent control plane.** Agent and bot traffic is growing fast and is hard to identify (DataDome, Fastly, Cloudflare) [W6][W7]. Fastly's AI Firewall and AI Runtime Control position policy enforcement, not GPUs, as the edge value [W7].
- **Security and sovereignty are the main buyer concerns, and the evidence is mostly vendor-sourced.** Prompt injection, data leakage and cross-border processing lead the lists [W8][W19]. One academic test shows edge-local sovereignty can fail silently on cloud fallback [W9].
- **Proof gap.** Akamai's own releases name no customers, no price and no quantified cost saving, apart from one $200M, four-year GPU cluster agreement [W2]. Developer feedback on Workers AI describes variable first-token latency and a limited model catalog [W14][W12].

## 2. Trends & threat landscape
**Inference and edge adoption**
- Gartner (Aug 10, 2026): AI-optimized IaaS spend $42B in 2026 vs $21.5B in 2025. Inference is $23.3B (55%) vs training $19B. 2027 projection is $66B, with inference at 59%. — *Moderate* (secondary coverage of Gartner release) [W4]
- Gartner (Thomas Bittman, via IT Magazine): by 2028, over 66% of enterprise-managed data will be created and processed outside traditional data centers or cloud. By 2029, over two-thirds of enterprises will use edge AI, up from about 10% in 2025. — *Moderate* (secondary) [W5]
- IDC (via same article): by 2030, half of enterprise AI inference workloads will run on endpoints or edge nodes. — *Moderate* (secondary) [W5]
- Gartner (March 2026, search summary): by 2030, 1T-parameter LLM inference will cost providers over 90% less than in 2025; agentic models need 5–30x more tokens per task, so total inference cost is still expected to rise. — *Moderate* [W3][W4]
- Cost and latency drivers named by IDC (via search summary): latency, cost, resilience, and network cost of moving edge data to the cloud. — *Weak* (search summary of secondary coverage) [W20]
- The "edge" in analyst forecasts mostly means endpoints, devices and enterprise sites, not CDN POPs. See Conflicts. — *Inference:* [W5]

**Agent and bot traffic (demand and threat)**
- DataDome Q3 2026: AI agent traffic grew 41.5% quarter over quarter to nearly 25B requests. Meta crawlers account for 49.7%. — *Moderate* (vendor first-party data, reported by Help Net Security) [W6]
- Agentic browser traffic rose from 12.5M requests (Aug) to 58.2M (Sep). In a sample of Meta's Muse agent, 99.3% of requests came from cloud and CDN infrastructure, and 8.9% hit sensitive endpoints (forms, login, payment, cart). — *Moderate* [W6]
- Fastly says machine-generated traffic passed 50% of its network in July and August 2026, and AI traffic grew 6.5x faster than human traffic Jan–May 2026. — *Weak* (vendor claim via a news site, no primary Fastly release found) [W7]
- Search summary of HUMAN Security: AI agent traffic grew 7,851% in 2025 from a small base; agentic traffic was 1.7% of AI-driven traffic by December 2025. Cloudflare's CEO stated in June 2026 that bots passed humans; Cloudflare Radar showed 57.5% automated HTML requests. — *Weak* (search summary, primary pages not read) [W18]
- Caution: "bots exceed humans" covers all automation, not just AI agents. AI-specific requests were about 1.7% of DataDome customer traffic (June 2026). — *Moderate* [W6][W18]
- DataDome: bot controls from OpenAI, Anthropic and Amazon do not cover agents that browse via a regular browser. Advice is to "validate agent identity, understand intent." — *Moderate* [W6]

**Platform moves**
- Akamai Inference Cloud launched Oct 28, 2025: NVIDIA RTX PRO 6000 Blackwell Server Edition GPUs, BlueField-3 DPUs, 4,200+ locations, 20 initial GPU locations, routine inference at the edge and heavier reasoning in central "AI factories." — *Strong* (first-party) [W1]
- Akamai AI Grid (Mar 16, 2026): orchestration layer routing each request to edge, regional or core; 4,400+ locations; goal is cost per token, time-to-first-token and throughput. Edge tier uses semantic caching, Akamai Functions (WebAssembly) and EdgeWorkers. $200M, four-year agreement for a multi-thousand GPU cluster. — *Strong* (first-party, claims unverified) [W2]
- Cloudflare (Aug 3–7, 2026 Agents Week): Workers AI and AI Gateway unified into one AI control plane ("one binding, one wallet, one dashboard"); model-first routing "up next." — *Strong* (first-party recap) [W10]
- Cloudflare (April 2026, secondary coverage): Infire LLM runtime in Rust, Kimi K2.5 as first frontier-scale open model on Workers AI, Unweight compression. Figures such as a 3x speedup are Cloudflare claims relayed by third-party write-ups. — *Weak* [W13]
- Fastly: AI Firewall (inline ML classifier for prompt injection in Fastly Compute), AI Runtime Control (virtual keys, token-spend visibility, rate limits, budgets, failover), expanded API Security. Inference stays in central GPU clusters. — *Weak* (single secondary article, Sep 21, 2026) [W7][W17]
- Hyperscalers (search summary of blog comparisons): AWS Local Zones, Wavelength, Outposts; Azure Local, Arc, Foundry Local; Google Distributed Cloud and Google AI Edge. Footprint is tied to telco partners, enterprise sites and on-prem. — *Weak* [W15]

**Pricing and packaging (benchmarks)**
- Cloudflare Workers AI: billed in Neurons, 10,000 free per day, then $0.011 per 1,000; per-token equivalents published per model; Workers Paid minimum $5/month. Per-model rates change on short notice (one model rose 140% effective Dec 1, 2026). Prefix caching discounts cached input. AI Gateway shares billing with Workers AI since Aug 2026. — *Weak-to-Moderate* (aggregator sites, not Cloudflare pricing page) [W12]
- Cloudflare agent cost has no single fee; the bill combines Workers, Durable Objects, inference, observability and optional tools. — *Weak* [W12]
- Conflicting figures exist (see Conflicts). One blog claims a June 2026 price cut averaging 52%; not corroborated. — *Weak* [W12]
- Akamai discloses no pricing; Inference Cloud is "available to qualified enterprise customers, access by request." Search summary says Akamai Cloud rents RTX PRO 6000 Blackwell GPUs by the hour and in clusters up to 8 GPUs. — *Strong* (no pricing) / *Weak* (GPU rental detail, search summary) [W2][W21]

## 3. Notable incidents & case studies
- **Edge-local sovereignty failure (research test).** An edge-local LLM agent exceeded its local model context with a 109 KB input; its framework silently fell back to a cloud API. DNS queries to the cloud provider appeared, with no user notice. Only DNS monitoring caught it. Single three-node testbed, directional only. — *Moderate* [W9]
- **Agent-related security incidents (aggregator-reported).** MCP-related events listed for 2026 include Azure DevOps MCP auth bypass (Apr), Sentry MCP "agentjacking" (Jun), a Hugging Face intrusion attributed to an autonomous agent system (disclosed Jul), Langflow command injection exploited in the wild (Oct), and a Mittwald MCP server compromise (Nov). Trend Micro (Jul 2026) reportedly found 2,054 of 9,695 MCP servers running with no authentication. — *Weak* (aggregator blogs; verify against primary disclosures before use) [W16]
- **Customer case studies at the edge.** No named customer deployments of CDN-edge inference were found in the sources read. Akamai cites industries only (gaming "sub-50 ms inference," financial services, media, retail). — *Strong* (that none are named) [W2]

## 4. Thought leadership & narratives
- **"Inference is distributed, so location matters."** Gartner's Hardeep Singh frames the shift as moving from model development to production, needing continuous real-time execution. Article-suggested vendor questions: where is capacity, does it meet latency near users or data, are latency guarantees offered (not just throughput). — *Moderate* [W4]
- **"Edge as governance layer."** Fastly's CPO Kelly Shortridge: enterprises need control at runtime and in production; edge is the efficient place to enforce policy before traffic reaches the model provider. — *Weak* (single secondary article) [W7]
- **"Central for training, grid for inference."** Akamai COO Adam Karon: centralized infrastructure remains best for training and frontier models; the grid extends inference outward. — *Strong* (first-party statement) [W2]
- **"Developers want LLM access, not GPUs."** Hacker News reaction to Fly.io's GPU retrospective (Feb 2025). Old but relevant to packaging: buyers may prefer API-level products over GPU rental. — *Weak* (old, anecdote) [W11]
- **Sovereignty is a runtime property, not an architectural guarantee** (academic argument, with mitigations proposed but not implemented). — *Moderate* [W9]
- **Prompt injection is structural, not a fixable bug** (Kiteworks, via search summary), so governance belongs at the data layer. — *Weak* [W19]

## 5. Customer/community sentiment
- **Developer pain points on edge serverless inference** (HN launch thread 2023 and blog reviews 2026): limited model catalog, variable first-token latency, no published p50/p95, no GPU placement control, few GPUs per POP, no KV cache persistence across requests. Common advice for large or real-time workloads is a dedicated GPU host. — *Weak* (anecdotes, 2023 thread, blogs; no Reddit threads found) [W14][W12]
- **Serverless GPU cold starts and cost**: Fly.io and RunPod users report 15–45 second cold starts and about 2x per-second pricing versus hourly. — *Weak* (adjacent platforms, search summary of HN) [W14]
- **CISO concern (NeuralTrust survey of 160+ CISOs, Jun 25, 2026):** 72% deploying or scaling agents, but only 10% in full production; 29% have comprehensive controls; top risks data leakage (62%) and prompt injection (58%); 19.5% had at least one agent incident. Vendor-run survey with no method disclosed; internally inconsistent figures. — *Weak* [W8]
- **Sovereignty:** Kiteworks (search summary) reports 29% cite cross-border AI transfers as a top exposure and that sovereignty is often solved for storage but not for where inference runs. A separate source says 93% of executives call AI sovereignty a priority. — *Weak* [W19]
- **Financial-market sentiment on edge:** Fastly shares rose roughly 32% in September 2026, which one article ties to the agent-governance launches. — *Weak* (stock commentary, auto-generated content) [W7][W17]

## 6. Content & blog angles
1. **"Your agent costs 5–30x more per task: where the savings actually are."** Ties Gartner's token multiplier and inference-spend crossover to semantic caching, routing and budget controls at the edge. [W3][W4][W2]
2. **"Three ways to run AI at the edge: GPUs, gateways, or guardrails."** Compare Akamai (distributed GPUs), Cloudflare (own GPUs plus unified gateway), Fastly (control layer over central GPUs). [W2][W10][W7]
3. **"The agent at your login page: what DataDome's 25B requests tell CDN customers."** 99.3% of sampled Muse traffic came from cloud and CDN infrastructure; 8.9% hit sensitive endpoints; identity validation is the ask. [W6]
4. **"Edge-local is not the same as sovereign."** Use the silent cloud-fallback test to argue for fallback policy, audit markers and in-region failover. [W9][W19]
5. **"What 'edge AI' means depends on who you ask."** Analyst edge forecasts cover devices and sites; CDN edge is a different tier. Frames where a CDN fits. [W5][W1]
6. **"Questions to ask an inference vendor beyond price per token."** Capacity location, latency guarantees (not just throughput), price predictability. Cites Gartner-based checklist and the Cloudflare per-model price change as an example of rate volatility. [W4][W12]
7. **"Why developers still complain about serverless GPU inference."** Cold starts, first-token variance, catalog limits; what a production-grade edge offering must publish (p50/p95 latency). [W14][W12][W11]
8. **"Agent security is a supply-chain problem too."** MCP incident timeline and what edge-side API and agent policy can and cannot cover; flag that aggregator data needs primary verification. [W16][W8]

## 7. Emerging risks
- **Silent data-boundary crossing** when edge inference falls back to cloud under load or attack (resource exhaustion as an attack path). [W9]
- **Agent identity spoofing:** DataDome reports AI agent spoofing up 45% between Feb and Jul 2026 (search summary). — *Weak* [W22]
- **Price and rate volatility** on per-model usage pricing (Cloudflare example). [W12]
- **GPU capacity at distributed sites** is thin per POP; availability under traffic spikes is a reported concern in serverless GPU reviews. — *Weak* [W12][W14]
- **Distributed-infrastructure governance** (provisioning, patching, monitoring many nodes) cited as a 2026 constraint; attribution to Gartner not verified. — *Weak* [W20]
- **Regulation:** a source ties agent controls to EU AI Act obligations with an August 2026 date; not verified against the regulation text. — *Weak* [W19]

## 8. Conflicts
- **Cloudflare Workers AI pricing.** Neuron-based pricing ($0.011 per 1,000 Neurons) [W12] conflicts with a blog's $2.50 / $10 per million tokens for Llama 3.1 8B, and with an uncorroborated claim of a 52% June 2026 price cut. Treat the outlier figures as unreliable; verify against the Cloudflare pricing page.
- **What "edge AI" means.** Analyst forecasts (Gartner 2/3 of enterprises by 2029; IDC half of inference at edge by 2030) refer to endpoints and edge nodes broadly [W5]; Akamai positions CDN-edge GPUs [W1][W2]. The forecasts do not directly validate demand for CDN-edge inference.
- **Bot traffic size.** "Bots passed humans" (57.5% automated HTML requests) [W18] versus AI-specific traffic at about 1.7% of DataDome traffic [W6]. Both can be true; they measure different things.
- **Fastly AI Accelerator launch date** differs across auto-generated finance articles (mid-2025 vs early 2026) [W17]; efficiency figures (9x faster, 90% fewer tokens) come from investor commentary.
- **Cloudflare GPU footprint.** One blog says catalog models are pre-loaded in every POP; another says POPs host only one or a few GPUs. Neither verified [W12][W14].

## 9. Open questions & gaps
1. No named, quantified customer case for CDN-edge inference; which workloads actually run there today and at what volume?
2. No published latency percentiles (p50/p95 time-to-first-token) or measured cost per token for Akamai, Cloudflare or Fastly. Needed to substantiate any "edge is faster/cheaper" claim.
3. Akamai pricing and packaging is undisclosed; how will it compare with Cloudflare Neuron pricing and hyperscaler GPU rental? (Market research should cover this.)
4. Primary sources not read: Gartner press release (403), HUMAN Security (403), Cloudflare pricing page, Fastly press releases, AWS/Azure/Google docs. Edge-specific analyst claims need primary Gartner/IDC/Forrester access.
5. Customer-side demand evidence (buyer interviews, RFP criteria, Reddit and forum sentiment) is thin; no Reddit threads surfaced.
6. Sovereignty and compliance: which regulations concretely require in-region inference, and do buyers treat CDN edge as meeting them?

## 10. Source index
| Tag | Title | Type | Location | Date | Notes |
|---|---|---|---|---|---|
| W1 | Akamai Inference Cloud Transforms AI from Core to Edge with NVIDIA | Vendor press release | https://www.akamai.com/newsroom/press-release/akamai-inference-cloud-transforms-ai-from-core-to-edge-with-nvidia | 2025-10-28 | Fetched. First-party; no quantified latency or cost. |
| W2 | Akamai Launches AI Grid Intelligent Orchestration ... 4,400 Edge Locations | Vendor press release | https://www.akamai.com/newsroom/press-release/akamai-launches-ai-grid-intelligent-orchestration-for-distributed-inference-across-4400-edge-locations | 2026-03-16 | Fetched. No named customers, no pricing. |
| W3 | Gartner Predicts That by 2030, Inference on a 1T-Parameter LLM Will Cost GenAI Providers Over 90% Less Than in 2025 | Analyst press release | https://www.gartner.com/en/newsroom/press-releases/2026-03-25-gartner-predicts-that-by-2030-performing-inference-on-an-llm-with-1-trillion-parameters-will-cost-genai-providers-over-90-percent-less-than-in-2025 | 2026-03-25 | Fetch returned 403; content from search summary only. |
| W4 | Gartner Marks First Year Inference Spending Beats AI Training | News (TechTimes) | https://www.techtimes.com/articles/323879/20260811/gartner-marks-first-year-inference-spending-beats-ai-training-55-cents-every-cloud-dollar.htm | 2026-08-11 | Fetched. Secondary coverage of Gartner; also cites EY, Goldman Sachs (not Gartner). |
| W5 | The Future of AI: Why Inferencing is Moving to the Network Edge | Trade article (IT Magazine) | https://itmagazine.com/2026/09/14/the-future-of-ai-why-inferencing-is-moving-to-the-network-edge/ | 2026-09-14 | Fetched. Secondary relay of Gartner and IDC; author "Editor." |
| W6 | Half the AI bot traffic hammering your website comes from Meta | News (Help Net Security) on DataDome Q3 2026 report | https://www.helpnetsecurity.com/2026/10/19/datadome-ai-agent-traffic-report/ | 2026-10-19 | Fetched. Vendor data (DataDome sells bot protection). |
| W7 | Fastly Ships AI Firewall and Runtime Control (wpnews, relaying Forkast News) | News aggregator | https://wpnews.pro/news/fastly-ships-ai-firewall-and-runtime-control-and-the-edge-just-became-a-layer | 2026-09-21 | Fetched. No primary Fastly release found; claims unverified. |
| W8 | The State of AI Agent Security 2026 (NeuralTrust) | Vendor survey blog | https://neuraltrust.ai/blog/the-state-of-ai-agent-security-2026 | 2026-06-25 | Fetched. Vendor-run, no method details, inconsistent figures. |
| W9 | Systems-Level Attack Surface of Edge Agent Deployments on IoT (arXiv 2602.22525v2) | Academic paper | https://arxiv.org/html/2602.22525 | 2026-04-21 | Fetched. EuroMLSys '26; small testbed, IoT context. |
| W10 | Everything we launched during Agents Week (Cloudflare) | Vendor blog recap | https://blog.cloudflare.com/agents-week-review-august-2026 | 2026-08-10 (updated 08-11) | Fetched. No pricing or benchmarks in recap. |
| W11 | We were wrong about GPUs (Hacker News thread on Fly.io post) | Community discussion | https://news.ycombinator.com/item?id=43053844 | 2025-02-14 | Fetched (first 100k chars). About Fly.io, not edge CDN; older than most sources. |
| W12 | Cloudflare Workers AI Pricing 2026: Plans & Hidden Costs (and related pricing/review aggregators) | Third-party pricing aggregator | https://costbench.com/software/llm-api-providers/cloudflare-workers-ai/ | 2026-10/11 | Search summary only. Not Cloudflare's own page; verify. Related: nextpj.net Agents pricing guide, subconscious.dev review. |
| W13 | The Agentic Web: Everything Cloudflare Launched in Agents Week 2026 | Third-party blog | https://xergioalex.com/blog/cloudflare-agents-week-2026/ | 2026-04 | Search summary only. Relays Infire, Kimi K2.5, Unweight claims. |
| W14 | Workers AI: Serverless GPU-powered inference (HN launch thread) | Community discussion | https://news.ycombinator.com/item?id=37674097 | 2023-09 | Search summary only. Over 2 years old, Weak. Also used for HN serverless-GPU cold start anecdotes. |
| W15 | MEC Platform Comparison: AWS Wavelength, Azure Edge Zones, GCP Distributed Cloud Edge | Third-party blog | https://www.5g6gacademy.com/learn/mec-platform-comparison-aws-azure-gcp | 2026 (date not confirmed) | Search summary only; check vendor docs. |
| W16 | AI agent security in 2026: incidents, prompt injection and CVE data (host0.ai; with GitHub awesome-ai-agent-attacks list) | Aggregator blog | https://host0.ai/blog/state-of-ai-agent-security-2026 | 2026 | Search summary only. Aggregator; incidents not verified at primary source. |
| W17 | Fastly financial coverage (Futuriom, FinancialContent, 9 Ventures) | News / investor commentary | https://www.futuriom.com/articles/news/why-fastlys-stock-is-suddenly-on-fire/2026/04 | 2026-02 to 2026-04 | Search summary only. Q4 2025 revenue $172.6M (+23%), 2026 guidance $700–720M; several are auto-generated. |
| W18 | The 2026 State of AI Traffic & Cyberthreat Benchmark Report (HUMAN Security) | Vendor report | https://www.humansecurity.com/learn/resources/2026-state-of-ai-traffic-cyberthreat-benchmarks/ | 2026 (monthly updates through Oct 2026) | Fetch returned 403; search summary only. Also relays Cloudflare Radar and CEO statement. |
| W19 | AI Agent Security for Business: Data-Layer Governance Guide 2026 (Kiteworks; with Moogle Labs, TechStoriess) | Vendor blogs | https://www.kiteworks.com/cybersecurity-risk-management/ai-agent-security-data-layer-governance/ | 2026 | Search summary only. Vendor marketing. |
| W20 | Edge AI blogs relaying IDC/Gartner (wpnews "AI inferencing is headed for the network edge"; DZone) | Secondary articles | https://wpnews.pro/news/ai-inferencing-is-headed-for-the-network-edge | 2026 | Search summary only. Gartner governance claim unverified. |
| W21 | Akamai Cloud / Inference Cloud coverage (itbrief, Constellation Research, Akamai May 2026 cloud blog) | Trade press / vendor blog | https://itbrief.news/story/akamai-rolls-out-nvidia-powered-ai-grid-at-the-edge | 2026-03 to 2026-05 | Search summary only (GPU rental by the hour, up to 8-GPU clusters). |
| W22 | AI Bot & Agent Traffic Trends 2026 (DataDome) | Vendor report page | https://datadome.co/resources/bot-and-agent-security-report/ai-traffic-trends/ | 2026 | Search summary only (spoofing +45% Feb–Jul 2026). |

## 11. Findings by document section
### NEED-1 Problem / Opportunity
- Inference spending passes training in 2026 ($23.3B vs $19B) and reaches 59% of AI-optimized IaaS in 2027; inference demand is distributed and latency-sensitive, unlike training. — *Moderate* [W4]
- Agentic tasks use 5–30x more tokens than a chatbot query, so inference cost per task rises even as per-token cost falls. — *Moderate* [W3][W4]
- Gartner: edge AI use at roughly 10% of enterprises in 2025, forecast above two-thirds by 2029; drivers are data volume, privacy/residency, real-time latency and cloud transport cost. — *Moderate* (secondary; forecasts are about edge broadly, not CDN edge) [W5]
- Agent and bot traffic is growing quickly and passes through cloud and CDN infrastructure (99.3% of sampled Muse requests), creating a need for identity validation and policy at the CDN layer. — *Moderate* [W6]
- Enterprises lack agent controls: 29% comprehensive security controls, 19.5% had an agent incident (vendor survey). — *Weak* [W8]
- Opportunity framing: the edge as a control and cost layer (semantic caching, routing, token budgets, AI firewall) in addition to a place to run models. — *Weak* [W2][W7][W10]

### NEED-2 Target Customer
- Industries named by Akamai: gaming (AI NPCs, sub-50 ms inference), financial services (personalization, fraud detection), media (transcoding, dubbing), retail (in-store AI, point of sale), and physical AI. No named customers. — *Moderate* (first-party, unnamed) [W2]
- Commerce agents and personalization, streaming inference and multi-step agents, physical AI (robots, vehicles, drones). — *Moderate* (first-party) [W1]
- Analyst edge use cases: manufacturing quality control, retail cameras, healthcare, driver assistance; healthcare, finance and manufacturing lead IDC's edge spend. — *Weak* (secondary, mostly device edge) [W5]
- Buyers with security and data-residency pressure, notably in Europe, care about where inference is processed. — *Weak* [W5][W19]
- Developer buyers prefer API-level access to GPU rental; production teams reach for dedicated hosts when catalogs or latency limits bite. — *Weak* [W11][W12]
- A $200M, four-year multi-thousand GPU cluster agreement indicates at least one large buyer for dedicated capacity (customer unnamed). — *Moderate* [W2]

### PROOF-2 Early Evidence
- Akamai launched Inference Cloud (Oct 2025, 20 initial locations) and AI Grid (Mar 2026, 4,400+ locations, thousands of Blackwell GPUs); the $200M cluster agreement is the only disclosed commercial proof. No quantified latency or cost results, no named customers, no pricing. — *Strong* (that evidence is thin) [W1][W2]
- Competitor proof points: Cloudflare unified Workers AI and AI Gateway (Aug 2026) and serves frontier-scale open models; Fastly reports agent-driven traffic and revenue growth (Q4 2025 revenue $172.6M, +23%), with financial-market enthusiasm. — *Weak-to-Moderate* [W10][W13][W17][W7]
- Pricing benchmark: Cloudflare Neurons ($0.011 per 1,000 after 10,000 free per day) with per-token equivalents; per-model rates can change quickly. — *Weak-to-Moderate* [W12]
- Developer evidence of edge inference limits (variable first token, catalog limits, no published percentiles). — *Weak* [W14][W12]
- Gaming "sub-50-millisecond inference" is the only quantified latency claim from Akamai; source is a press release summary. — *Weak* [W2]

### PROOF-3 Risks & Unknowns
- Silent cloud fallback can break edge sovereignty; resource exhaustion could be used to induce it. — *Moderate* [W9]
- Prompt injection and data leakage are the top agent risks; 2026 incidents often involve MCP and supply chain (aggregator-reported). — *Weak* [W8][W16]
- Agent identity spoofing and non-declared agentic browsers evade crawler-name controls. — *Moderate* [W6][W22]
- Competitive risk: Cloudflare owns developer mindshare and the platform bundle; Fastly competes on control layer without GPU capex; hyperscalers hold enterprise on-prem and telco edge. — *Weak* [W10][W7][W15]
- Capacity risk: few GPUs per POP at distributed sites; GPU availability under spikes. — *Weak* [W14]
- Price volatility and complexity of usage-based agent billing. — *Weak* [W12]
- Evidence risk: analyst edge forecasts do not isolate CDN-edge inference; many figures here come from vendor or secondary sources. — *Inference:* [W5][W8]
- Unknowns: customer case studies, latency percentiles, Akamai pricing, regulatory requirements for in-region inference (see §9).

### IDEA-2 Differentiation (supplementary, not requested)
- Akamai distinguishes itself with a request-level orchestration layer across edge, regional and core, on 4,400+ locations, with semantic caching and WebAssembly functions at the edge. — *Moderate* (first-party) [W2]
- Fastly differentiates on inline policy enforcement without GPUs; Cloudflare on unified gateway plus model catalog. — *Weak* [W7][W10]
