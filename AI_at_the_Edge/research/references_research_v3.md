# References Research: AI_at_the_Edge
_Version: v3 · 2026-12-08 · Previous: v2 · Added: 2 sources ([S12], [S13], internal Akamai PoC documents, both fully read) · Focus: "VMs on edge servers to host Akamai Functions and Akamai Inference; feasibility, overhead, isolation, security, operations, limits"_

[S1]-[S9] are first-party Akamai TechDocs pages (carried over unchanged from v1, read as data). [S10] is a Gartner reprint that returned HTTP 403 (no content read). [S11] is an Akamai research paper (landing view only). NEW in v3: [S12] and [S13] are internal Akamai documents (a PoC analysis and a strategy/PoC summary) about running the Ghost edge server in VMs on Caribou and Ferret hardware. Both were read in full (11 and 8 pages) and treated as data. [S12] gives no document date; it says the PoC "began late March" (year not stated) and lasted three weeks. [S13] gives no date; its text says the Delivery business is "exiting 2025 at -5% year-over-year", which suggests 2026 authorship (Inference). Neither shows a formal author field. [S12] closes with a contributor list (see §10).

## 1. Executive summary
- Akamai Functions is a serverless PaaS on WebAssembly (Spin/Wasmtime) that runs in Akamai Cloud regions ("more than 25 regions"), not in the CDN pipeline on every edge node. [S1][S6]
- It complements EdgeWorkers (JavaScript/V8 in the CDN, thousands of locations). EdgeWorkers governs how traffic flows. Functions governs what happens to data (business logic, APIs, AI inference endpoints). [S2]
- The public docs conflict on inference. The comparison page lists "AI inference" as a Functions use. The use-cases page says AI agents can call inference but "inference itself runs outside of functions". [S2][S3]
- Hard limits make Functions unsuitable for hosting models. Standard tier is 20 MiB memory, 500 ms CPU and 15 s wall time. Extended is 128 MiB, 1000 ms and 30 s. Bundle size is capped at 128 MiB. [S5]
- Agent Sandbox (Tech Preview, page updated 2026-11-20) runs agent-generated JS/TS/Python in a deny-by-default Wasm sandbox on Functions, and "integrates directly" with Akamai Inference (Beta). The docs give no details on Inference. [S4]
- The Akamai paper "The State of AI Inference 2026" (landing view) states organizations mandate under 250 ms response and 99.9+% availability; 60% say proximity to users is critical; 64% use dynamic routing/fallback; 77% lack unit-level cost tracking. Method and sample not visible. The "64% sub-250 ms" figure in [M9] does not match [S11]. [S11][M9]
- NEW (feasibility): An internal PoC ran the full Ghost edge server stack unchanged inside Type 1 (Proxmox VE/KVM) VMs on two high-end servers, Caribou (96 threads) and Ferret (192 threads). Functional parity held on about 800k regression tests, and server-side latency matched bare metal at P90-P99. [S12][S13]
- NEW (performance): Aggregate HTTP HOC-hit throughput was about 35% higher (5 VMs vs Caribou bare metal: 122,052 vs 91,579 rps) and about 65% higher (12 VMs vs Ferret bare metal: 422,000 vs 254,532 rps) than bare metal. The gain comes from using CPU that bare-metal Ghost leaves idle on large servers, not from a lower virtualization cost. [S12]
- NEW (purpose): The stated motive is cost and convergence: put Ghost, Managed Container Service (MCS) and Akamai Functions (Fermyon) on the same physical edge nodes, stop buying separate hardware for edge compute, and meet a 10% YoY network-capacity efficiency target. [S13]
- NEW (gap): The PoC measured Ghost-in-VM only. The only statement about Functions is one sentence in [S13] that the PoC "confirms feasibility of co-location" with one MCS instance and one Function (Fermyon) workload. No co-location test data, no Functions measurements and no inference or GPU content are in either document. [S12][S13]
- NEW (conflict): [S13] plans Functions on edge servers (FF/ESSL), while [S6] places Functions in 25+ Akamai Cloud regions today. [S13] describes this as a future vision, so it is a roadmap gap, not an error. [S6][S13]

## 2. Problem signals
- Origin compute is the problem Functions targets: offload origin compute without CDN execution-model limits. Examples are API calls served from the nearest region, SSR leaving the origin with data APIs only, and session validation under 50 ms. — *Moderate* [S3]
- EdgeWorkers is "intentionally constrained" (low CPU, memory and time) so heavy workloads cannot cause contention in small CDN regions. This leaves a gap for heavier edge logic, which Functions fills. — *Strong* [S2]
- Agent-generated code that runs without human review needs strong isolation. The Sandbox is aimed at AI app builders, code-execution tools and multi-tenant SaaS. — *Moderate* [S4]
- As GenAI moves into production, the paper says organizations mandate response times under 250 ms and availability of 99.9+%. — *Weak* (vendor, method not shown) [S11]
- A "latency wall": 60% of businesses say proximity to users is critical, yet most still use single-region clouds. — *Weak* [S11]
- 64% of teams use dynamic routing and fallback layers; 77% lack unit-level cost tracking. — *Weak* [S11]
- NEW: Today MCS "Edge context" exists on edge POPs but is not co-present with Ghost on an EdgeServer, so edge compute products need physically distinct hardware. That raises Network CapEx and leaves bare-metal compute stranded and underutilized. — *Moderate* (internal stakeholder statement) [S13]
- NEW: Business pressure: the Delivery business exited 2025 at -5% YoY, and the Delivery vBU is mandated to deliver 10% YoY efficiency improvement in network capacity and to keep Network CapEx within thresholds. — *Moderate* (internal statement, no underlying financials) [S13]
- NEW: Ghost is "primarily optimized" for low core counts (the X8, 16 threads) and is hard to make NUMA-aware, so large servers (Caribou, Ferret) run it with idle CPU. Bare-metal CPU use was 40.8% on Caribou (HTTP) and 40.0% (SSL), against about 80% on X8. — *Strong* (first-party measurement) [S12]
- NEW: Custom workloads such as CloudWrapper and ES-LT (high disk, moderate network, low CPU) waste CPU on Caribou and Ferret because they must fit existing hardware models. — *Moderate* [S12]
- NEW: Expanding edge compute is limited by ISP "right of first refusal" contracts for new points of presence. Virtualization is proposed as a way to grow compute on existing servers without new capital commitment. — *Moderate* [S13]

## 3. Customer / user evidence
- Use-case examples are illustrative scenarios (a retailer, a financial data provider, a news platform, a SaaS, a streaming provider), not named customers. — *Strong* (that no customers are named) [S3]
- No customer counts, adoption data or case studies appear in any of the nine Akamai TechDocs pages. — *Strong* (absence) [S1][S3][S6]
- Intended users are developers who build with Spin and deploy with `spin aka deploy`. Personal accounts are for experimentation. Team accounts are for production and carry contract-defined limits. — *Strong* [S1][S6]
- The paper's landing view shows survey-style percentages but no respondent profile, sample size or field dates. — *Strong* (that these are not shown) [S11]
- NEW: Neither internal document contains external customer evidence or demand data. The only named user group is public sector partners who need Impact Level 5/6 (IL5/IL6) style isolation. This is stated as a goal, with no customer named and no evidence that any customer asked for it. — *Moderate* (stated goal, no demand evidence) [S12][S13]
- NEW: Internal customers of the platform are Akamai product teams (MCS, Functions/Fermyon, CloudWrapper, MCH, ES-LT, Delivery). — *Moderate* [S12][S13]

## 4. Market & competitor notes (internal)
- Akamai positions the Sandbox against "proprietary or container-heavy options" on instant-start Wasm isolation, global deployment and pay-per-invocation pricing. No prices or named competitors. — *Weak* (vendor claims) [S4]
- Akamai describes Functions as "a globally distributed PaaS" with geo-replication on by default and routing to the fastest responding region. — *Moderate* [S1]
- Inference: the 25+ regions of Functions differ from the 4,400+ locations cited in AI Grid material (context §2). "Edge" for Functions today means Akamai Cloud regions. — *Weak* [S2][S6]
- The paper's framing is "distributed intelligence" against centralized, single-region cloud, and names no competitors. — *Weak* [S11]
- NEW: [S13] states the Delivery business "is trailing competitors in growth". It names no competitors and gives no benchmark. — *Weak* [S13]
- NEW: [S13] states that "Akamai needs to be ready for an AI-Grid future where the network caches, routes, and streams AI inference scaling and managing the Agentic Front Door." This is the only AI mention in either document, and it gives no design, workload or measurement. — *Moderate* (stated as a strategic aim) [S13]
- NEW: Hypervisor options for production: induct and maintain an open-source KVM kernel, or license a solution from a trusted vendor. A prior evaluation with Edera (a Type 1 hypervisor) and a "Kata (KVM) vs Edera" comparison is referenced but not included. — *Moderate* [S12][S13]

## 5. Technical constraints & dependencies
- **Runtime and layer.** Functions uses WebAssembly (Spin) in Akamai Cloud regions. EdgeWorkers uses JavaScript (V8) in the CDN/HTTP pipeline. — *Strong* [S2]
- **Triggers.** Only the `http` trigger is supported for Spin apps now. Cron is Tech Preview. Key-Value store is Limited availability. — *Strong* [S1][S8][S5]
- **Inference placement.** "Inference itself runs outside of functions." The Sandbox works with any OpenAI-compatible model and integrates with Akamai Inference (Beta). — *Strong* [S3][S4]
- **Sandbox maturity and isolation.** Tech Preview, about one-minute steps, deny-by-default network, hard CPU/memory limits (values not given), risky APIs removed. Long-running and microVM support planned, undated. Needs Spin CLI 4.0.0+, Rust `wasm32-wasip2`, Node.js, Python 3.12, `wac` 0.12.0+, `wasm-tools` 1.246.1+. — *Strong* [S4]
- **Data access.** Functions KV and customer-managed MySQL, PostgreSQL and Redis; outbound HTTP to any hostname. Managed PostgreSQL and Redis are on the roadmap. — *Strong* [S2][S5]
- **Languages.** Rust, JS/TS, Python and Go are recommended for production. — *Strong* [S7]
- **Edge integration.** Functions can be the origin for an Akamai Property. EdgeWorkers can call Functions. — *Strong* [S9][S3]
- **Security integration.** Inside Akamai Cloud, Functions can work with API Acceleration and App & API Protector. — *Moderate* [S1]
- **Identity.** Akamai Control Center is the identity provider. — *Strong* [S6][S9]
- **Inter-function calls.** Calls via public URL add CDN round-trip latency. Use local service chaining. — *Strong* [S5]
- **Performance target context.** The paper cites sub-250 ms response and 99.9+% availability. Inference: PM should define what "250 ms" covers. — *Weak* [S11][S4][S5]
- NEW: **VM design tested.** Each edge node (Ghost plus the full ALSI stack: kernel, OS, standard processes) runs as its own VM on Proxmox VE (open-source AGPLv3, KVM/QEMU, described as Type 1). Each VM simulates a physical machine: its own IP space, serial number, rack location, MAC address, separate backend and frontend networks, iptables rules and TCP/TLS characteristics. Ghost and allied code ran with zero changes. — *Strong* [S12][S13]
- NEW: **Test VM size.** 16 vCPUs (threads), 32 GB RAM, 4 x 430 GB NVMe (logically partitioned), bridge/VF/SR-IOV networking, mirroring the X8 bare-metal unit. — *Strong* [S12]
- NEW: **Hardware.** X8: Intel 8-core/16 threads, 32 GB RAM, 5 x 434 GB SSD. Caribou-J: AMD 48-core/96 threads, 256 GB, 5 x 2 TB NVMe. Ferret (Foxhound-DVT): AMD 96-core/192 threads, 768 GB, 10 x 1.8 TB NVMe. "Cores" in the document means logical threads. — *Strong* [S12]
- NEW: **Resource partitioning.** vCPUs mapped to physical cores and aligned to chiplet/CCD boundaries (L3 cache isolation on AMD EPYC); RAM and disk partitioned; network bandwidth partitioned with SR-IOV via smart NICs (NVIDIA/Mellanox, Intel). — *Strong* (design, as described) [S12][S13]
- NEW: **Tuning state.** Most PoC tests used simply configured SR-IOV drivers and unpinned host CPUs, with bare-metal configuration reused as is. The authors expect better results from better VirtIO SCSI drivers, more I/O queues, PCI pass-through for SR-IOV and CPU pinning with host isolation. Instrumentation that relies on low-level hardware calls (for example `rdmsr` for clock speeds) needs development work. — *Moderate* (authors' expectation, untested) [S12]
- NEW: **Disk planning.** A Caribou-p/l has 10 drives (about 12 TB) while an X8 has 5 x 480 GB. Proposal: cut Caribou drives into 500 GB segments and give each X8-sized VM four (2 TB). The current disk "flit" calculation counts write calls and does not account for NVMe IOPS, so it needs a fix. Most production machines show p99.5 disk flit usage of only 40%, which leaves headroom. — *Moderate* [S12]
- NEW: **Network and IPs.** Replacing one edge machine with several VM edges raises IP needs. Suggested first step: deploy only "no-VIP" regions on VMs. Heterogeneous region support must be brought to "classic regions" to mix workload VMs (e.g. a CloudWrapper VM with a large disk next to standard 16-core VMs). — *Moderate* [S12]
- NEW: **Spiky traffic.** Smaller VMs have less headroom for spikes, which can spread traffic to other machines. In steady state, cache distribution depends on traffic load, not hardware, with mapping (such as HSAF) routing traffic. — *Moderate* (reasoning, not measured) [S12]
- NEW: **Co-location target.** [S13] wants Ghost, MCS (OCI containers) and Functions (Fermyon, WebAssembly) on the same physical node, so the Edge Entrypoint supports OCI containers and Wasm functions as well as EdgeWorkers. Its "Tomorrow" diagram shows Ghost as "Application 1" and OCI environments for customer and Akamai first-party workloads as Applications 2..N on one ALSI edge server. — *Moderate* (vision and one-line claim) [S13]
- NEW: **Hypervisor-or-container.** The "Encapsulate Ghost" option is worded "a standardized hypervisor or container runtime". The PoC tested only the VM path (Proxmox/KVM). — *Strong* (that only the VM path was tested) [S12][S13]
- NEW: **Memory per instance.** HTTP: X8 2.44 GB, Caribou bare metal 3.18 GB, 2.2 GB per VM. SSL: 3 GB, 4.7 GB (Ferret table) and 2.45 GB per VM. Ghost process memory is a few GB, small against the 32 GB VM allocation. — *Strong* [S12]

## 6. Metrics & data points
| Metric | Value | Source | Strength |
|---|---|---|---|
| Regions (Functions) | "more than 25" | [S6] | Moderate (no list) |
| CPU time (Standard / Extended) | 500 ms / 1000 ms | [S5] | Strong |
| Memory (Standard / Extended) | 20 MiB / 128 MiB | [S5] | Strong |
| Wall time (Standard / Extended) | 15 s / 30 s | [S5] | Strong |
| EdgeWorkers execution time | under 10 s | [S2] | Strong |
| Functions default execution time | 30 s default, extendable (differs from Standard 15 s in [S5]) | [S2][S5] | Strong (conflict, see §8) |
| Request / response body | 10 MiB each | [S5] | Strong |
| Headers | 64 count, 32 KiB total | [S5] | Strong |
| Outbound subrequests | 10,000 per minute per Function | [S5] | Strong |
| Bundle size | 128 MiB | [S5] | Strong |
| Functions per account | 50 | [S5] | Strong |
| Deploys per account per hour | 20 | [S5] | Strong |
| Application variables | 1024 B each, 4096 B combined | [S5] | Strong |
| KV store | 1000 reads/s, 50 writes/s per Function | [S5] | Strong |
| Cron | 10 per account | [S5] | Strong |
| Logs | 1 MiB/line, 10 MiB/invocation, 60-day retrieval | [S5] | Strong |
| `spin aka` plugin | 50 API calls/min per user | [S5][S6] | Strong |
| Sandbox step duration | about one minute | [S4] | Moderate |
| Session-validation example | under 50 ms (illustrative) | [S3] | Weak |
| Response-time target (paper) | under 250 ms; no % shown | [S11] | Weak |
| Availability target (paper) | 99.9+% | [S11] | Weak |
| Proximity to users critical | 60% | [S11] | Weak |
| Dynamic routing / fallback | 64% | [S11] | Weak |
| No unit-level cost tracking | 77% | [S11] | Weak |
| Sample size / method (paper) | Not shown | [S11] | n/a |
| NEW HTTP 1 KB HOC-hit throughput: X8 bare metal | 22,551 rps (16 cores; CPU 80.79%) | [S12] | Strong |
| NEW same: Caribou bare metal (96 cores) | 91,579 rps (CPU 40.81%; 1,040 rps/core) | [S12] | Strong |
| NEW same: 5 VMs on Caribou (80 cores aggregate) | 122,052 rps (~35% higher; CPU about 84% avg; 1,525 rps/core) | [S12] | Strong |
| NEW same: Ferret bare metal (192 cores; Ghost uses 184) | 254,532 rps (CPU 70-100%; 1,383 rps/core); measured with a non-production binary optimized for Ferret | [S12] | Strong (caveat) |
| NEW same: 12 VMs on Ferret (192 cores) | 422,000 rps (~65% higher; CPU 83.5%; 2,198 rps/core) | [S12] | Strong |
| NEW SSL 1 KB HOC-hit: X8 / Caribou BM / 5 VMs | 16,731 / 74,384 / 91,362 rps (~23% higher; CPU 80.66% / 39.97% / 80.64%; per core 1,045 / 845 / 1,142) | [S12] | Strong |
| NEW TTFB, HTTP HOC-hit, Caribou (X8 / BM / VM) | P90 0 ms all; P95 1/1/1 ms; P99 1/1/1 ms; P99.5 1/1/2 ms | [S12] | Strong |
| NEW TTFB, SSL HOC-hit, Caribou (X8 / BM / VM) | P90 0; P95 1; P99 1; P99.5 1/1/1 ms | [S12] | Strong |
| NEW TTFB, HTTP HOC-hit, Ferret (X8 / BM / 12 VMs) | P90 0/0/0; P95 1/1/0; P99 1/1/1; P99.5 1/1/2 ms | [S12] | Strong |
| NEW MIDO test (10% HOC hit, 72% disk hit, 18% forward fetch; about 500 KB objects; constant 1,800 rps), X8 BM vs 1 VM on Caribou | CPU 27% vs 20.1%; disk read IOPS 1,153 vs 925; write IOPS 135 vs 220; read latency 0-1 ms 92.6% vs 92.3% | [S12] | Strong |
| NEW MIDO TTFB (X8 BM vs 1 VM) | P90 6.5 vs 4.9 ms; P95 9.7 vs 6.4; P99 16.9 vs 9.7; P99.5 20.7 vs 11.3 | [S12] | Strong |
| NEW Functional parity test | about 800k "ESTests" (Ghost regression suite) matched bare metal | [S12][S13] | Moderate (pass criteria not given) |
| NEW PoC duration | three weeks, dev and QA teams, "began late March" (year not stated) | [S12] | Moderate |
| NEW Idle-capacity figure | most production machines p99.5 disk flit usage about 40% | [S12] | Moderate |
| NEW Deployment time today | about 30 minutes to receive configuration and certificates on a new or long-idle Ghost machine; VM cloning could cut this | [S12] | Moderate (claim, not tested) |
| NEW Business figures | Delivery -5% YoY exiting 2025; 10% YoY network-capacity efficiency target; core delivery and security revenue "$1.6B" | [S13] | Moderate (stated, not sourced) |

Notes on reading the performance numbers:
- VM-vs-bare-metal gains are against Ghost on the whole large server, which leaves about 60% of CPU idle (Caribou). They are not VM-vs-same-hardware overhead. Inference: the PoC does not isolate the pure virtualization penalty, and no run shows one bare-metal 16-thread Ghost against one 16-vCPU VM on identical hardware for HTTP/SSL HOC-hit. [S12]
- The VM runs use newer, faster CPUs than X8 (the document itself says so), so X8-vs-VM per-core comparisons are not like-for-like. [S12]
- The sole disk-path test is one VM at constant 1,800 rps, network-bound at 80% flit. It does not stress disk contention among many VMs. [S12]
- No Ferret SSL, multi-VM MIDO or mixed-tenant (Ghost + MCS + Functions) results are reported. [S12]

## 7. Decisions & non-goals (as stated by the docs)
- Do not choose between EdgeWorkers and Functions. Use each at its layer. — *Strong* [S2][S3]
- Functions is not the inference host. Inference runs elsewhere (Akamai Inference or any OpenAI-compatible endpoint). — *Strong* [S3][S4]
- Not stated: GA dates for Functions or the Sandbox, microVM/long-running support dates, Inference (Beta) scope. — *Strong* (absence) [S4][S6]
- The paper states no product commitments on the landing view. — *Moderate* [S11]
- NEW: [S13] assesses three options. "Do nothing" (dedicated servers for MCS and Functions) is "high cost in the long run" and misses the capex and 10% targets. "Rewrite Ghost for native multi-tenancy" (refactor C/C++ Ghost to act as a multi-tenant hypervisor) is a "massive, multi-year" effort with "extreme risk" to the core $1.6B delivery and security revenue. "Encapsulate Ghost in a virtualized environment" is rated "lower cost and low risk" and "the only viable path". This is an internal advocacy assessment with no cost figures. — *Moderate* [S13]
- NEW: Decision implied by [S13]: Ghost becomes a "first-class tenant" with MCS and Fermyon tenants. The document does not record an approved decision or a schedule. — *Moderate* [S13]
- NEW: Stated non-goal for the PoC: side-channel mitigations were disabled because every workload was Akamai-owned. The authors say mitigations must be enabled when mixing third-party or MCS-type workloads, switchable with a kernel boot option. — *Strong* [S12]
- NEW: Next steps named: evaluate or license the hypervisor for production compliance; build "a technical path to unified visibility validating traffic for co-located tenants"; adapt install, delete, block-list, recover and scorch operations to include the hypervisor; add separate hypervisor health monitoring; do production tuning. — *Strong* (as stated) [S12][S13]

## 8. Conflicts
- **Inference on Functions.** [S2] lists "AI inference" and "AI inference endpoints" as Functions workloads. [S3] says "inference itself runs outside of functions". Reading: Functions hosts the endpoint and logic that calls an inference backend, not the model. [S12][S13] do not resolve this: neither says anything about inference hosting or GPUs.
- **Wall time.** [S2] says "30 seconds default, extendable". [S5] says Standard is 15 s and Extended is 30 s. Likely a tier-naming difference.
- **Scale of "edge".** Functions runs in 25+ Akamai Cloud regions [S6]. EdgeWorkers runs on all edge locations [S2]. Context cites 4,400+ locations for AI Grid. NEW: [S13] plans Functions (Fermyon) and MCS on edge servers in the "FF/ESSL" edge platform. This conflicts with [S6] only as a current-state versus target-state gap: [S13] says MCS edge context is today not co-present with Ghost, so Functions on edge servers is not in production per these sources. Whether the public docs' "regions" already include edge POP hardware is unknown.
- **Where the idea's "VM" sits.** The idea under study is VMs on edge servers that host Functions and Inference. In [S12][S13] the VM hosts Ghost (delivery), and Functions and MCS are co-located tenants, not run inside the Ghost VM. Neither document designs a VM or Wasm host for Functions or Inference. Treat the idea as an extension of the PoC, not something it demonstrated. [S12][S13]
- **"PoC confirms feasibility of co-location" vs the evidence.** [S13] claims the PoC confirms co-location of Ghost with one MCS instance and one Fermyon Function. [S12], the detailed results, has no co-location test, no MCS or Functions metrics and no mixed-tenant security run. It also says mitigations stayed off for Akamai-only stacks and would be needed for MCS-type workloads. Treat the co-location claim as unsupported by data in these two documents.
- **"Validated tenant isolation" vs scope of test.** [S13] says tenant isolation was "successfully validated". [S12] describes the isolation design (CPU pinning, SR-IOV, separate identities) and states side-channel mitigations were disabled and not needed. No attack, noisy-neighbor or fault-injection test is reported, and all tenants were first-party Ghost. Isolation against hostile third-party code (the Functions and Sandbox case) is not shown.
- **IL5/IL6 compliance.** [S13] says the isolation is "critical" to reaching IL5/IL6 and that a "secure variant" provides it. No compliance assessment, accreditation work or gap analysis appears. Treat as an aspiration.
- **Document-internal inconsistencies in [S12].** (a) Ferret RAM is "786GB" in tables and "768 GB" in the hardware list. (b) Caribou drives: "5 x 2 TB NVMe" (Caribou-J) in the hardware list, "Caribou-p/l 10 drives, 12 TB" in the disk section. These may be different models. (c) The Ferret bare-metal baseline used a "non-production binary optimized for Ferret hardware", so the 65% gain is against a non-standard baseline. (d) Narrative and [S13] say the "minor increase" is at P99 (1 ms vs 2 ms), but the table puts the 2 ms at P99.5. (e) "Type 1" is claimed for Proxmox VE (KVM); this is how the document classifies it, though KVM is often described as Linux-hosted. Do not rely on the label. (f) The Caribou throughput-per-core note says "much higher than Ferret" in the Ferret table (likely a typo). (g) In the Caribou HTTP table, bare-metal throughput per core is computed on 88 cores in the SSL table but shown as "96 cores" in the HTTP header. (h) [S13] gives "2 ms vs 1 ms" and "P90-P99" comparability; MIDO shows VM faster than bare metal, which the authors do not explain beyond NVMe vs SSD (X8 bare metal used SSD, the VM used NVMe), so that comparison is again not like-for-like.
- **Limit values.** [S4] says Sandbox CPU and memory limits exist but gives no values. [S5] gives Functions limits only.
- **Is [S11] the same source as [M9]?** Likely yes for the paper, but [M9] may blend more than one document; n=200 in context cannot be verified from [S11].
- **77% unit economics.** Matches [M9]. **64% sub-250 ms. Does not match**: [S11] gives 64% as dynamic routing/fallback. Treat as unverified.
- **Gartner [S10].** Unreadable (HTTP 403).

## 9. Open questions & gaps
1. What exactly is Akamai Inference (Beta): models, GPU locations, APIs, pricing, eligibility? [S4] Neither [S12] nor [S13] says whether inference runs on edge servers; the edge hardware described (X8, Caribou, Ferret) is CPU and NVMe only, with no GPU mentioned. Matters for IDEA-2 and PROOF-2.
2. How do Functions, Sandbox, Inference Cloud and AI Grid fit as one architecture, and which of them would run in VMs on edge servers? [S13] mentions only an "AI-Grid future".
3. Is there any data for co-location of Ghost with MCS and Fermyon Functions on one node (CPU contention, delivery latency impact, Sev 1 risk, isolation with mitigations on)? [S13] claims it; [S12] shows none. Matters for PROOF-2 and PROOF-3.
4. What is the performance cost of enabling side-channel mitigations, which are needed for third-party workloads and were disabled in the PoC? [S12]
5. What is the real virtualization overhead on identical hardware (same cores, same drives), and how does the result change after hypervisor tuning? [S12]
6. Which hypervisor goes to production (inducted open-source KVM or licensed vendor, Proxmox vs Edera vs Kata), and what are its security-compliance, support and cost implications? [S12][S13]
7. How would Functions (Wasm/Spin) and MCS be scheduled on a Ghost-hosting node: inside separate VMs, alongside as containers, or on a shared hypervisor? Who controls the resource split when delivery traffic spikes? [S13]
8. What is the COGS model behind the "mathematical path" to the 10% efficiency target? [S13] gives no calculation, only rps and per-core gains.
9. Rollout scope: which regions, how many IPs, which hardware (Caribou, Ferret only?), and whether "no-VIP regions first" is the plan. [S12]
10. Where does the "64% need sub-250 ms" figure come from, and what does the full paper show? [S11][M9]
11. What does the Gartner reprint [S10] say? Needs authenticated access or a PM-supplied copy.
12. Exact dates and authors of [S12] and [S13] (not stated) and whether the linked sub-documents (detailed test results, Grafana dashboards, Edge Compute Strategy, Kata vs Edera summary) can be supplied.

## 10. Source index
| Tag | Title | Type | Location | Date | Notes |
|---|---|---|---|---|---|
| S1 | Akamai Functions: Welcome | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/welcome | "Updated 14 days ago" at fetch (about mid-Nov 2026) | Overview, features, preview labels |
| S2 | Akamai Functions and EdgeWorkers Comparison | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/akamai-functions-and-edgeworkers-comparison | Not shown | Comparison table, data stores |
| S3 | Akamai Functions and EdgeWorkers Use Cases | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/use-cases | 2026-08-19 | Illustrative scenarios; inference caveat |
| S4 | Akamai Agent Sandbox (Tech Preview) | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/akamai-agent-sandbox-tech-preview | 2026-11-20 | Sandbox; Inference (Beta) mention only |
| S5 | Quotas and Limits | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/quotas-and-limits | Not shown | All numeric limits |
| S6 | FAQ | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/faq | Not shown | Regions, accounts; silent on pricing, GA, cold starts |
| S7 | WebAssembly Language Support Matrix | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/webassembly-language-support-matrix | Not shown | Language/WASI/Spin SDK matrix |
| S8 | HTTP Trigger Reference | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/http-trigger-reference | 2026-10-08 | Only the http trigger |
| S9 | Integrate with Property Manager | First-party docs | https://techdocs.akamai.com/akamai-functions/docs/integrate-with-property-manager | Not shown | Origin type "Functions" tutorial |
| S10 | Gartner reprint (id 00ThR00000XVQrYUAX; title unknown) | Analyst reprint | https://www.gartner.com/doc/reprints?id=00ThR00000XVQrYUAX&ct=261120&st=sb | Unknown | UNREADABLE: HTTP 403. No findings drawn. |
| S11 | The State of AI Inference 2026 (Akamai research paper) | Vendor research paper | https://www.akamai.com/resources/research-paper/the-state-of-ai-inference | "© 2026" only | Landing/summary view only. Likely the same paper as [M9] |
| S12 | Edge Server in a VM - Analysis and Results | Internal PoC report (PDF, 11 pages, 424 KB) | AI_at_the_Edge/references/Edge Server in a VM - Analysis and Results.pdf | Not stated ("PoC began late March", three weeks) | Read in full. Ghost-in-VM benchmarks on X8, Caribou, Ferret; viability, trade-offs. Contributors listed: Uttaran Dutta, Uday Midha, Nitish Roy, Aaron Kong, Vaibhav M, Navya Chintaparthi, Diwaker Gupta, Mangesh Kasbekar, Smita Aeron, Pankaj Partani, Soham Koley. Links to Grafana and a detailed test doc are not included. |
| S13 | Ghost-in-a-Shell: Edge Server Multi-Tenancy PoC | Internal strategy and PoC summary (PDF, 8 pages, 363 KB) | AI_at_the_Edge/references/Ghost-in-a-Shell _ Edge Server Multi-Tenancy PoC.pdf | Not stated (text refers to "exiting 2025") | Read in full. Strategic alignment, options, vision diagrams, PoC outcomes, conclusion. Author not stated. Links to Edge Compute Strategy, CTG goals and Kata vs Edera summary are not included. |

## 11. Findings by document section
### IDEA-1 Idea Statement
- Proposal (Inference): Akamai's public docs describe Functions (Wasm, Akamai Cloud regions), the Agent Sandbox and Akamai Inference (Beta) as separate layers. The idea statement should state which layer it covers. — *Weak* [S1][S3][S4]
- The internal strategy says: encapsulate Ghost in a virtual environment so Ghost, MCS (OCI containers) and Akamai Functions (Fermyon) share the same physical edge servers, so the Edge Entrypoint supports OCI containers and Wasm functions as well as EdgeWorkers. This is the closest internal statement of the idea. — *Moderate* [S13]
- Akamai's framing of the problem is a "latency wall", answered by "distributed intelligence". — *Weak* (vendor positioning) [S11]
- Scope note: the internal work virtualizes Ghost (delivery) and co-locates compute tenants. It does not describe VMs that host Functions or Inference themselves. — *Strong* (observed absence) [S12][S13]

### IDEA-2 Differentiation
- Functions and EdgeWorkers are complementary layers. EdgeWorkers (V8, every edge node) handles traffic logic. Functions (Wasm/Spin, Akamai Cloud regions) handles application logic and AI inference endpoints. — *Strong* [S2]
- Agent Sandbox claims instant-start Wasm isolation, global deployment and pay-per-invocation pricing. Unverified, unpriced. — *Weak* [S4]
- Functions inherits Akamai CDN, API Acceleration and App & API Protector integration. — *Strong* [S1][S9]
- Open standards base: Spin, Wasmtime, WASI. — *Strong* [S2][S7]
- The Sandbox works with any OpenAI-compatible model and integrates with Akamai Inference (Beta). — *Strong* [S4]
- Constraint on the "edge inference" story: inference runs outside Functions, and Functions runs in 25+ regions, not on every CDN node. — *Strong* [S3][S6]
- Possible differentiation angle (distribution plus routing), vendor-run. — *Weak* [S11]
- NEW: Differentiating asset: Akamai owns a distributed fleet of edge servers with a delivery workload already on them. Co-locating compute on those servers (instead of buying separate hardware) would let Akamai add edge compute without new points of presence, and the internal document says this sidesteps ISP right-of-first-refusal limits. — *Moderate* [S13]
- NEW: Layered resource control (hard CPU/RAM/disk/SR-IOV partitioning under a hypervisor) lets delivery and compute share a machine, and "when delivery traffic spikes, Ghost can claim CPU; when idle, ASAP workloads can utilize the hardware". Dynamic reallocation is stated as a design goal and was not shown in the PoC. — *Weak* (stated goal) [S13][S12]
- NEW: Software-defined provisioning could let workloads move between core cloud regions and the Edge Entrypoint "without hardware-specific refactoring". Stated as future, untested. — *Weak* [S13]

### NEED-1 Problem / Opportunity
- Developers building AI app builders, code-execution tools and multi-tenant SaaS need to run agent-written code safely. — *Moderate* [S4]
- EdgeWorkers' low limits leave heavier edge logic without a CDN-adjacent home. — *Strong* [S2][S3]
- Control-plane example via OpenAPI and MCP server. — *Weak* [S3]
- Production GenAI is held to under 250 ms and 99.9+%; 60% say proximity is critical. — *Weak* [S11]
- 77% lack unit-level cost tracking. Matches [M9]. — *Weak* [S11][M9]
- NEW: Internal problem: edge compute products today need physically separate hardware from Ghost, which raises Network CapEx and strands compute. Delivery grew -5% YoY exiting 2025 and must find 10% YoY efficiency. — *Moderate* [S13]
- NEW: Quantified underuse: Ghost on large servers leaves about 60% CPU idle (Caribou bare metal CPU 40.81% HTTP, 39.97% SSL). — *Strong* [S12]
- NEW: The AI-Grid need is stated in one sentence ("network caches, routes, and streams AI inference ... Agentic Front Door") without design or data. — *Moderate* [S13]
- NEW: Public-sector demand is cited as a reason (IL5/IL6-grade isolation for partners building compliant applications), with no customer evidence. — *Weak* [S13]

### NEED-2 Target Customer
- Primary users are developers who use Spin and `spin aka`. Sandbox targets AI app builders, code-execution tools and multi-tenant SaaS. — *Strong* [S1][S4]
- Illustrative verticals only; no named customers. — *Weak* [S3]
- Enterprise accounts are sales-assisted. — *Moderate* [S5][S6]
- The paper does not identify a segment. — *Weak* [S11]
- NEW: Internal buyers and consumers of the capability are Akamai Delivery (cost), Edge Compute/ASAP (MCS, Functions), and public sector partners (isolation). Workloads named: MCH, CloudWrapper, ES-LT. — *Moderate* [S12][S13]

### PROOF-1 Hypotheses
- Candidate hypotheses (Inference): (a) agent builders will pay for Wasm-isolated execution if start time and price beat container sandboxes; (b) Functions-hosted agent logic plus Akamai Inference (Beta) can meet a latency target the PM sets. No data. — *Weak* [S4][S5]
- Candidate hypothesis (Inference): teams lacking unit-level cost tracking would value cost visibility; teams using fallback routing would value resilient routing. — *Weak* [S11]
- NEW: Hypotheses stated by the internal documents: (a) virtualizing Ghost lets compute tenants share edge servers with a low risk to delivery; (b) pooling stranded CPU yields the 10% YoY efficiency gain ("mathematical path"). (b) rests on rps and per-core gains with a non-like-for-like baseline and no cost model. — *Moderate* [S12][S13]
- NEW: Candidate hypothesis (Inference): Functions and inference-support workloads (low CPU, spiky, stateless) can run on idle Ghost-server capacity without raising delivery latency beyond the 1-2 ms server-side TTFB seen in the PoC. Not tested. — *Weak* [S12]

### PROOF-2 Early Evidence
- Maturity today: Sandbox is Tech Preview, Cron is Tech Preview, KV is Limited availability, Akamai Inference is Beta. — *Strong* [S1][S4][S5]
- Documented Functions performance limits: Standard 20 MiB, 500 ms CPU, 15 s wall; Extended 128 MiB, 1000 ms, 30 s. — *Strong* [S4][S5]
- No latency percentiles, cold-start figures, customers or pricing in the TechDocs pages. — *Strong* (absence) [S3][S6]
- Presence in "more than 25 regions". — *Moderate* [S6]
- Demand survey figures from the Akamai paper are vendor-run; one figure mismatches [M9]. — *Weak* [S11][M9]
- Gartner reprint [S10] unreadable; no analyst evidence. — *Strong* (that it was not read) [S10]
- NEW (feasibility): Ghost and the full ALSI stack ran unchanged inside Proxmox VE/KVM VMs on Caribou and Ferret; about 800k regression tests matched bare metal. — *Strong* (first-party, unreviewed externally) [S12][S13]
- NEW (throughput): HTTP HOC-hit aggregate 122,052 rps (5 VMs) vs 91,579 (Caribou bare metal), +35%; 422,000 (12 VMs) vs 254,532 (Ferret bare metal), +65% (baseline is a non-production binary); SSL +23% on Caribou. Per-core: Caribou 1,040 to 1,525; Ferret 1,383 to 2,198. — *Strong* [S12]
- NEW (latency): Server-side TTFB P90-P99 0-1 ms on bare metal and VMs; P99.5 rises 1 ms to 2 ms on VMs in the HTTP tests (Caribou and Ferret). Disk-served requests (MIDO, 1 VM): P99 9.7 ms vs 16.9 ms bare metal, with NVMe vs SSD differences. — *Strong* [S12]
- NEW (overhead): 1 VM vs X8 bare metal at 1,800 rps: CPU 20.1% vs 27%, so no visible virtualization penalty at that load. Memory per Ghost instance about 2.2-2.45 GB per VM. — *Strong* [S12]
- NEW (isolation design): own IP, MAC, serial, network stack, iptables, TCP/TLS characteristics per VM; vCPU pinning aligned to CCD boundaries; SR-IOV bandwidth partitioning. — *Strong* (design) [S12][S13]
- NEW (co-location): one sentence in [S13] claims co-location of Ghost with one MCS instance and one Fermyon Function was confirmed. No data in [S12]. — *Weak* (claim without data) [S13][S12]
- NEW (no inference evidence): neither document contains inference or GPU measurements. — *Strong* (absence) [S12][S13]

### PROOF-3 Risks & Unknowns
- Maturity risk: preview and beta labels, no GA or pricing, undated roadmap. — *Strong* [S4][S6]
- Resource ceilings: 20-128 MiB memory, 128 MiB bundle, 20 deploys per account per hour limit heavy workloads. — *Strong* [S5]
- Scale limits: 50 functions per account, 10,000 subrequests per minute, KV 50 writes/s, no managed PostgreSQL or Redis. — *Strong* [S2][S5]
- Cron not guaranteed on schedule. — *Strong* [S5]
- Documentation inconsistency on inference and wall-time defaults. — *Moderate* [S2][S3][S5]
- Geographic footprint: Functions 25+ regions vs CDN edge thousands of locations. — *Strong* [S2][S6]
- Only the HTTP trigger is supported. — *Strong* [S8]
- Evidence risk: demand statistics trace to Akamai's own paper; one figure mismatches. — *Strong* [S11][M9]
- NEW (security): the PoC disabled side-channel mitigations because all code was Akamai-owned. Third-party workloads (customer containers, Functions, agent code) require mitigations on, as in today's shared-host MCS deployment. Their cost to throughput is unmeasured, so the headline +35%/+65% may not hold for a mixed-tenant node. — *Strong* (stated by authors) [S12]
- NEW (security): production hypervisor not chosen; must be maintained open-source KVM or a licensed vendor, with compliance review. A way to see and validate traffic of co-located tenants must still be built. IL5/IL6 is an aim, not a finding. — *Strong* [S12][S13]
- NEW (stability): protecting delivery from "volatile third-party edge compute workloads" and avoiding Sev 1 incidents is a stated goal; no fault-isolation or noisy-neighbor test is reported. — *Strong* (absence) [S13][S12]
- NEW (operations): all network operations (install, delete, block-list, recover, scorch) need hypervisor integration; hypervisor health needs separate monitoring; extra IPs per VM; disk capacity and flit calculation need rework (NVMe IOPS not modelled); heterogeneous regions needed for mixed VM shapes; smaller VMs have less spike headroom. — *Strong* [S12]
- NEW (measurement quality): baseline for Ferret is a non-production binary; VM runs use faster CPUs and NVMe vs X8 SSD; tests are HOC-hit and one MIDO profile; tuning was minimal; some document inconsistencies (RAM, drive counts, P99 vs P99.5). — *Strong* (observed) [S12]
- NEW (business): the cost case rests on rps per server, not on a cost model; the "-5% YoY" and "$1.6B" figures are stated without source. — *Moderate* [S13]
- NEW (fit): Wasm Functions and containers use their own runtimes; no document explains how they would sit on a Proxmox/KVM node, or how Akamai Inference (possibly GPU-backed) would be hosted. — *Strong* (gap) [S12][S13]

### NEXT-1 Next Experiments
- Candidate experiments (Inference): deploy a sample agent to the Sandbox with an OpenAI-compatible model and Akamai Inference (Beta) to measure end-to-end latency; ask the account team for Sandbox limits, Inference terms and pricing. — *Weak* [S4][S5]
- Obtain the full "State of AI Inference 2026" report and the Gartner reprint, then re-run references research. — *Weak* [S10][S11]
- NEW (Inference, from gaps in [S12]/[S13]): (1) run Ghost VMs alongside a Spin/Wasm Functions workload and an MCS container on one Caribou/Ferret node with side-channel mitigations ON and measure delivery TTFB P99/P99.5 and tenant throughput; (2) repeat the single-VM vs bare-metal comparison on identical hardware and after tuning (pinning, PCI pass-through); (3) run noisy-neighbor and hostile-tenant isolation tests; (4) test inference on a CPU-only node and decide whether a GPU-bearing edge SKU is required; (5) build the COGS model behind the 10% target. — *Weak* (proposals) [S12][S13]
- NEW: Request the linked material: detailed test doc, Grafana dashboards, Edge Compute Strategy (ASAP), Kata vs Edera summary. — *Moderate* [S12][S13]

### NEXT-2 Recommendation
- No evidence yet for a go decision. The public docs support "validate before committing" because key products are preview or beta. — *Weak* [S4]
- NEW: Internal evidence supports the viability of virtualizing the delivery edge server (functional parity, matching server-side latency, higher aggregate throughput on large servers). It does not yet support hosting Functions or Inference on edge servers. Inference: the logical next gate is a mixed-tenant PoC with mitigations on, before any claim about Functions or Inference on edge-server VMs. — *Weak* (Inference) [S12][S13]

### Snapshot proposals
- Related product / program: Akamai Functions (Spin/Wasm), Akamai Agent Sandbox (Tech Preview), Akamai Inference (Beta), EdgeWorkers [S1][S2][S4]; Ghost edge server, Managed Container Service (MCS), Akamai Serverless Application Platform (ASAP), edge platform FF/ESSL, Proxmox VE/KVM PoC on Caribou and Ferret [S12][S13] (proposal)
- Known constraints: inference runs outside Functions; Tech Preview/Beta status; Standard tier 20 MiB memory, 500 ms CPU [S3][S4][S5] (proposal)
- Known constraints (evidence): demand statistics are vendor-run with no visible method; the Gartner reprint is gated (403) [S10][S11] (proposal)
- Known constraints (PoC): side-channel mitigations were off in the PoC and must be on for third-party tenants; production hypervisor not chosen; co-location with MCS/Functions asserted but not measured; no inference or GPU evidence [S12][S13] (proposal)
- Stage evidence: internal PoC (three weeks) completed for Ghost-in-VM; no decision or schedule recorded [S12][S13] (proposal)
