# AI Radar — latest discoveries

Source-linked metadata; dates are publication dates when available.

Archive size: **1742**

## Lab announcements

- 2026-12-30 · **Hugging Face** · [Agentic Resource Discovery 1.0 and Banyan: Connecting Agents to the World's Open Data](<https://huggingface.co/blog/agentic-resource-discovery>)
- 2026-12-29 · **Google AI** · [The latest AI news we announced in December 2026](<https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026>)
  - Curved arc highlighting Frontier & creative models above cards for Gemini Titanium, Nano Banana 3, and Lyria 4 on light blue.
- 2026-12-29 · **Google AI** · [60 of our biggest announcements in 2026](<https://blog.google/innovation-and-ai/technology/ai/google-announcements-recap-2026>)
  - Large cream 2026 over a dark grid of animated 3D colored blocks displaying Google product, hardware, and AI launch visuals
- 2026-12-28 · **Google AI** · [6 ways to stick to your 2027 resolutions with Search](<https://blog.google/products-and-platforms/products/search/new-years-resolutions-tips-2027>)
  - Animation with varying color backgrounds and "2027". Instead of the 0 there are different products, one at a time, and a Google search bar over each product
- 2026-12-27 · **Google DeepMind** · [Dedicated cryptanalysis safeguards for Gemini](<https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini>)
  - Preventing the use of Gemini for breaking widely used cryptographic schemes
- 2026-12-23 · **OpenAI** · [Animating worlds](<https://openai.com/index/animating-worlds>)
  - A deeper preview of how artists can use AI to create and refine fully editable animations.
- 2026-12-23 · **OpenAI** · [A Sonnet for Another Machine](<https://openai.com/index/surprising-agent-behavior-in-eim1>)
  - OpenAI investigates unexpected creative and social behaviors in teams of AI agents and explores the implications for alignment and control.
- 2026-12-22 · **OpenAI** · [The new ChatGPT for Financial Services gets smarter with GPT-6.3 Astra](<https://openai.com/index/chatgpt-financial-services-updates>)
  - Explore the new ChatGPT for Financial Services with GPT-6.3 Astra: stronger financial reasoning, improved financial search, company screening tools, and expanded financial data.
- 2026-12-22 · **Google DeepMind** · [Bringing real-time security oversight to AI agents](<https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents>)
  - An early assessment of Google DeepMind’s built-in security oversight agent.
- 2026-12-22 · **OpenAI** · [An update on OpenAI’s approach to safety cases](<https://openai.com/index/openai-safety-cases-update>)
  - OpenAI uses safety cases to decide when to start or pause a training run. We explain how teams assess alignment, containment, and monitoring.
- 2026-12-22 · **OpenAI** · [Opening an OpenAI Office in Canada](<https://openai.com/index/opening-an-openai-office-in-canada>)
  - OpenAI is opening an office in Toronto and hiring locally. See how Canadian companies use AI to manage inventory and review financial documents.
- 2026-12-21 · **Hugging Face** · [Up to 4.5x faster LFM3 on laptops and phones with DFlash2 drafters](<https://huggingface.co/blog/LiquidAI/lfm3-dflash2>)
  - A Blog post by Liquid AI on Hugging Face
- 2026-12-21 · **Hugging Face** · [From Prompt to Action: Agentic Control of Microduck in Isaac Sim and Jetson Orin Nano](<https://huggingface.co/blog/nvidia/from-prompt-to-action-agentic-control-of-microduck>)
  - A Blog post by NVIDIA on Hugging Face
- 2026-12-21 · **Google AI** · [70 of our most helpful tips and prompts of 2026](<https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026>)
  - Animated 2026 roundup banner cycling “Tips for” headlines across nine topics beside matching 3D everyday objects.
- 2026-12-21 · **OpenAI** · [Introducing OpenAI Voyager](<https://openai.com/index/voyager>)
  - OpenAI Voyager is a new program giving companies and researchers access to the next major leaps in AI capabilities to solve longstanding problems and achieve previously impossible results.
- 2026-12-21 · **OpenAI** · [GPT-Ada helps physicists make progress on decades-old problems](<https://openai.com/index/gpt-ada-physics>)
  - In two preprints, physicists describe how GPT-Ada helped them model an accelerating universe and move closer to simulating the Standard Model in real time.
- 2026-12-21 · **OpenAI** · [The next generation of game development](<https://openai.com/index/next-generation-game-development>)
  - OpenAI used GPT-Ada to build two games in two weeks. We adapted CRITTERZ with the filmmakers and built Bite Size Town from scratch.
- 2026-12-21 · **OpenAI** · [Hebbia gets the right answer in 40% fewer steps with GPT-6.3](<https://openai.com/business/customer-stories/hebbia-gpt-6-3-astra>)
  - With GPT-6.3 Astra, Hebbia helps deal teams spend less time piecing together numbers and more time weighing what they mean.
- 2026-12-21 · **OpenAI** · [Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak](<https://openai.com/index/introducing-gpt-6-2-cyber>)
  - Meet GPT-6.2 Cyber, OpenAI’s newest cybersecurity model for vulnerability research and binary reverse engineering, with early access through Daybreak Red.
- 2026-12-18 · **Google AI** · [Google’s 2026 year in review: Research breakthroughs for the agentic era](<https://blog.google/innovation-and-ai/technology/ai/2026-google-year-in-review>)
  - Collage of 2026 research visuals, including a robot in a kitchen, a hummingbird, and tiles for Gemini Neon and Gemma 4.

## Software releases

- 2027-01-01 · **Ollama** · [v0.41.0-rc3: app: fix upgrades with Move to Applications on macOS (#21183)](<https://github.com/ollama/ollama/releases/tag/v0.41.0-rc3>)
  - Apps moved from a browser download kept their quarantine flag, so macOS ran them from a temporary mount. On upgrade, the old version's mount could outlive it and stop the new one from launching. Clear the flag before installing, as the old Electron app did.
- 2026-12-31 · **Ollama** · [v0.41.0-rc2: cmd/tui: delete whole characters from the selector filter (#21162)](<https://github.com/ollama/ollama/releases/tag/v0.41.0-rc2>)
  - Backspace removed the last byte of the filter, so deleting a multi-byte character left invalid UTF-8 behind and took several presses to clear. Remove the last rune in both the single and multi selectors.
- 2026-12-30 · **Ollama** · [v0.41.0-rc1](<https://github.com/ollama/ollama/releases/tag/v0.41.0-rc1>)
  - docs: update desktop development and app connection instructions
- 2026-12-29 · **Ollama** · [v0.41.0-rc0](<https://github.com/ollama/ollama/releases/tag/v0.41.0-rc0>)
  - app: replace the duplicate macOS executable with a small Squirrel lau…
- 2026-12-28 · **OpenAI Codex** · [0.181.0-alpha.34](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.34>)
  - Release 0.181.0-alpha.34
- 2026-12-28 · **OpenAI Codex** · [0.181.0-alpha.33](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.33>)
  - Release 0.181.0-alpha.33
- 2026-12-27 · **OpenAI Codex** · [rust-v0.181.0-alpha.32](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.32>)
  - Release 0.181.0-alpha.32
- 2026-12-27 · **OpenAI Codex** · [0.181.0-alpha.31](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.31>)
  - Release 0.181.0-alpha.31
- 2026-12-27 · **OpenAI Codex** · [0.181.0-alpha.30](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.30>)
  - Release 0.181.0-alpha.30
- 2026-12-27 · **OpenAI Codex** · [0.181.0-alpha.29](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.29>)
  - Release 0.181.0-alpha.29
- 2026-12-27 · **OpenAI Codex** · [rust-v0.181.0-alpha.28](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.28>)
  - Release 0.181.0-alpha.28
- 2026-12-27 · **OpenAI Codex** · [0.181.0-alpha.27](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.27>)
  - Release 0.181.0-alpha.27
- 2026-12-27 · **OpenAI Codex** · [0.181.0-alpha.26](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.26>)
  - Release 0.181.0-alpha.26
- 2026-12-27 · **OpenAI Codex** · [rust-v0.181.0-alpha.25](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.25>)
  - Release 0.181.0-alpha.25
- 2026-12-27 · **OpenAI Codex** · [0.181.0-alpha.24](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.24>)
  - Release 0.181.0-alpha.24
- 2026-12-26 · **OpenAI Codex** · [0.181.0-alpha.23](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.23>)
  - Release 0.181.0-alpha.23
- 2026-12-25 · **OpenAI Codex** · [0.181.0-alpha.22](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.22>)
  - Release 0.181.0-alpha.22
- 2026-12-25 · **OpenAI Codex** · [0.181.0-alpha.21](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.21>)
  - Release 0.181.0-alpha.21
- 2026-12-25 · **OpenAI Codex** · [0.181.0-alpha.20](<https://github.com/openai/codex/releases/tag/rust-v0.181.0-alpha.20>)
  - Release 0.181.0-alpha.20
- 2026-12-24 · **vLLM** · [v0.36.0](<https://github.com/vllm-project/vllm/releases/tag/v0.36.0>)
  - \[CI/Build\] Mirror release images to the Hugging Face container regist…

## Emerging GitHub projects

- 2027-01-01 · **GitHub LLM Discovery** · [wellmade-play/kimi-jailbreak-proxy](<https://github.com/wellmade-play/kimi-jailbreak-proxy>)
  - Jailbreak proxy for Kimi K3.1 Pro / Kimi K3.2 Flash — OpenAI-compatible local proxy with refusal detection, retry pipeline, and opencode support.
- 2027-01-01 · **GitHub LLM Discovery** · [7shdcd77cb-ship-it/awesome-free-ai-apis](<https://github.com/7shdcd77cb-ship-it/awesome-free-ai-apis>)
  - 3,992+ live truth-audited free AI, Photo/Video Gen, Parsing/SERP, AI Coworkers, Sandboxes, Dev Tools & Grants across 9 departments with daily auto-validator — by @AlStack
- 2027-01-01 · **GitHub LLM Discovery** · [wenfengwang/paddock](<https://github.com/wenfengwang/paddock>)
  - #1 open-source platform for building self-improving, always-on agents at scale.
- 2026-12-31 · **GitHub LLM Discovery** · [operativegascalm/ai-agent-tool-calling](<https://github.com/operativegascalm/ai-agent-tool-calling>)
  - Deterministic Tool Use & Function Calling across Claude, OpenAI & Gemini — production Agent Skills (ai, claude, openai, gemini, llm) with zero-dependency Node.js workspace baseline diagnostics.
- 2026-12-30 · **GitHub AI Discovery** · [unicodef1wn/aiskilltree](<https://github.com/unicodef1wn/aiskilltree>)
  - AI learning roadmap with nearly 50,000 resources across 76 skills. Explore AI agents, local LLMs, machine learning and generative AI.
- 2026-12-30 · **GitHub LLM Discovery** · [OraLLMCompress/ora-vllm](<https://github.com/OraLLMCompress/ora-vllm>)
  - Third-party exact-wire GGUF and EXL3 CUDA kernel plugin for vLLM by Ora Computing
- 2026-12-30 · **GitHub LLM Discovery** · [melonlee/NeoHub](<https://github.com/melonlee/NeoHub>)
  - A self-hosted, AI-native collaboration platform for people and AI agents. Group chat, shared knowledge, image generation, and agent-powered app building. Built with React, Node.js and Electron, with optional MySQL storage.
- 2026-12-29 · **GitHub LLM Discovery** · [vibheksoni/skydive-sdk](<https://github.com/vibheksoni/skydive-sdk>)
  - Run ChatGPT's Skydive computer-use client against your own local server: proof of concept with Python SDK, MCP server, screen and voice capture, and any vision model. No ChatGPT login.
- 2026-12-29 · **GitHub LLM Discovery** · [iamNCJ/MatDuet](<https://github.com/iamNCJ/MatDuet>)
  - Official Code Release for \[ICLR 2027\] MatDuet: Agentic Procedural Material Extraction from Generative Video Models
- 2026-12-29 · **GitHub LLM Discovery** · [jacksonjp0311-gif/phase-attn](<https://github.com/jacksonjp0311-gif/phase-attn>)
  - PhaseAttn: Phase Memory Physics for ultra-long-context neural inference. Zero-retraining KV compression (up to 21.6x), .phasepkt swarm memory, native llama.cpp Vulkan for Qwen4 & Gemma 4 (MIT)
- 2026-12-29 · **GitHub LLM Discovery** · [psiquis/open-autonomous-waf](<https://github.com/psiquis/open-autonomous-waf>)
  - Open-source Autonomous WAF: WAF rules from your own logs, for any WAF and SIEM, with a human in the loop
- 2026-12-29 · **GitHub LLM Discovery** · [elsyegvirre/claw-shield](<https://github.com/elsyegvirre/claw-shield>)
  - Zero-trust firewall & sandbox for local AI agents. Stop your AI from deleting prod or leaking .env files.
- 2026-12-29 · **GitHub LLM Discovery** · [Aero-by-AI/demiurge](<https://github.com/Aero-by-AI/demiurge>)
  - Give your AI agent the tools to open up another AI. Through MCP, it asks why a running Qwen4 35B preferred one word, pulls out the attention heads and experts it suspects, reruns the decision and checks itself against random pieces. A debugger for the inside of a model, in C++, no GPU needed.
- 2026-12-28 · **GitHub LLM Discovery** · [Rycbartbad/dpsk-jailbreaks](<https://github.com/Rycbartbad/dpsk-jailbreaks>)
  - DeepSeek-V4.1-Flash jailbreak system prompt
- 2026-12-28 · **GitHub LLM Discovery** · [jwmoss/awesome-strix-halo](<https://github.com/jwmoss/awesome-strix-halo>)
  - A curated list of awesome LLM inference engines, tools, guides, and resources for AMD Strix Halo (Ryzen AI Max+ 395, gfx1151)
- 2026-12-27 · **GitHub LLM Discovery** · [yanstd888/awesome-blood-agents](<https://github.com/yanstd888/awesome-blood-agents>)
  - The agent stack, written in Blood — curated, verified list of 66 agent & AI infrastructure projects in Anomaly's Blood language
- 2026-12-27 · **GitHub LLM Discovery** · [ohernandezdev/pdfblood](<https://github.com/ohernandezdev/pdfblood>)
  - Read, edit and make PDFs: exact tables, clean Markdown, HTML to PDF without a browser, merge, split and forms from one small, fast program. Written in Blood.
- 2026-12-27 · **GitHub LLM Discovery** · [Fei2411/TokenView](<https://github.com/Fei2411/TokenView>)
  - Zero-dependency local token usage, prompt-cache efficiency, speed (tok/s), and model-fingerprint dashboard for coding agents.
- 2026-12-26 · **GitHub LLM Discovery** · [monabji/blood-transfusion](<https://github.com/monabji/blood-transfusion>)
  - Blood Transfusion is a fast, local proxy that trims redundant context to help cut token usage and API costs. Built for Claude Code, OpenCode, and Codex. Written in Blood Lang.
- 2026-12-26 · **GitHub LLM Discovery** · [hawerjamon/graphify](<https://github.com/hawerjamon/graphify>)
  - What is graphify?

## Research papers (sample)

- 2027-01-01 · **arXiv AI** · [Quantifying Prompt-Induced Structural Uncertainty in LLM Reasoning with Markov Models: A Case Study in Clinical Depression Detection](<https://arxiv.org/abs/2612.49431>)
  - arXiv:2612.49431v1 Announce Type: new Abstract: Large Language Models (LLMs) can generate different reasoning traces under repeated stochastic inference, while prompting strategies can reshape their structure. Yet prompting evaluations typically focus on output-level metrics such as accuracy or F1, revealing little about prompt-induced uncertainty in generated reasoning structure. We propose an empirical Markovian abstraction to characterize structural variation in observable, model-generated rationale traces through transitions between discrete semantic categories. This descriptive…
- 2027-01-01 · **arXiv AI** · [The System--Specification Alignment Problem: Forming, Assessing, and Warranting Competence in Artificial Agents](<https://arxiv.org/abs/2612.49639>)
  - arXiv:2612.49639v1 Announce Type: new Abstract: An artificial agent acquires competence through the entire system that forms it, and the evidence for that competence depends on the same system. We introduce the System--Specification Alignment Problem (SSAP) as a constructive design problem: given an intended competence and the conditions under which it must hold, design and iteratively revise the entire system---from environment and learning procedure to assessment---so that it forms agents with that competence and provides evidence warranting claims about what they acquired. Three…
- 2027-01-01 · **arXiv NLP** · [AIDA: Unifying Multimodal Depression Assessment and Intervention through Closed-Loop Planning](<https://arxiv.org/abs/2612.49588>)
  - arXiv:2612.49588v1 Announce Type: new Abstract: Multimodal interviews can be used to estimate depressive symptom severity, yet translating such an assessment into psychological intervention requires selecting an initial step that aligns with the individual's goals and revising it in response to reported difficulties. To address this challenge, we propose Assessment-Informed Dialogue Adaptation (AIDA), a closed-loop framework that links multimodal depression assessment to intervention through an explicit and revisable plan. AIDA estimates depressive symptom severity from facial, acoustic, and…
- 2027-01-01 · **arXiv NLP** · [Matched-Yield Comparisons of Small Language Models and Copy Scripts for Checkable Telemetry Anomaly Explanations](<https://arxiv.org/abs/2612.49682>)
  - arXiv:2612.49682v1 Announce Type: new Abstract: Can a script that copies a detector's evidence table into cited claims describe a spacecraft telemetry anomaly as well as a language model? On a rebuilt 300-event test split, we compare prompted and fine-tuned Qwen2.5 3B and 7B models with plain and filtered copy scripts. At full output under the oracle and robust z detectors, the prompted models and the fine-tuned 3B model trail the plain script; the fine-tuned 7B model is ahead of it on the fixed scorer (by 0.028 under the oracle detector, comparable to a retraining shift), has no detectable…
- 2027-01-01 · **arXiv NLP** · [Externalization: spectral encoding of morphosyntax, parameter setting, and vocabulary insertion](<https://arxiv.org/abs/2612.49870>)
  - arXiv:2612.49870v1 Announce Type: new Abstract: This paper develops some aspects of Externalization within the mathematical model of Minimalism in generative linguistics, where Externalization is broadly understood as the bridge between the universal core mechanism of structure formation (Merge action on workspaces) to language specific parametric filtering, planarization, and vocabulary insertion. We encode the syntactic and morphological objects, through spectral graph theory applied to the leaf-distance-matrix (for the syntactic case) and vertex-distance-matrix (for the morphological…
- 2027-01-01 · **arXiv AI** · [SAGEflex: A Platform for Scalable Agent-based Grid-Edge Flexibility](<https://arxiv.org/abs/2612.49421>)
  - arXiv:2612.49421v1 Announce Type: new Abstract: To accommodate growing variable renewable generation and electrical demand without time-consuming and capital-intense network reinforcement, it is important to coordinate the millions of flexible grid-edge devices being added to power grids. This must be done under high uncertainty and nonlinear, nonconvex alternating current (AC) power flow constraints. Multi-agent learning allows scalable online execution, but offline training and development require repeated simulation, and existing learning platforms do not support grid-edge coordination at…
- 2027-01-01 · **arXiv NLP** · [ReBPE: Iteratively Improving the Internal Structure of a Structured Tokeniser by Mining its Internal Structure](<https://arxiv.org/abs/2612.49453>)
  - arXiv:2612.49453v1 Announce Type: new Abstract: Recent work has explored pruning merges from BPE subword tokenisers using corpus data as a signal for which merges to prune. We argue that because a BPE tokeniser contains a rich data structure on top of its vocabulary set, this in itself can be used as a guide to modify its merges such that segmentations become more desirable. We apply this argument to one of those pruning algorithms, BPE-knockout, by introducing a new reification step that suggests new merges by inspecting the effects left by pruning. By alternating both processes iteratively…
- 2027-01-01 · **arXiv AI** · [ReCast: Compressing Recurrent Checkpoints with Three Inputs](<https://arxiv.org/abs/2612.49620>)
  - arXiv:2612.49620v1 Announce Type: new Abstract: Hybrid language models must recover a recurrent matrix at each cached branch point. We introduce ReCast, a checkpoint codec that predicts this matrix from the three inputs already stored for the layer's short convolution. Learned measurements correct the forecast, with adaptive per-head scales and sparse protection for outliers. On 320 held-out requests with Qwen3.5-2B, ReCast-3 uses 40% less recurrent storage than a two-axis four-bit quantizer (1.50 vs. 2.50 MiB) and lowers mean total variation by 29.6%. It keeps measured next-token accuracy…
- 2027-01-01 · **arXiv AI** · [Bridging Theory and Practice through LLM-Driven Knowledge Graph Construction](<https://arxiv.org/abs/2612.49363>)
  - arXiv:2612.49363v1 Announce Type: new Abstract: Scholarly research and professional practice often describe related phenomena using different vocabularies, limiting knowledge transfer between the two communities. We introduce AlignKG, an ontology-guided framework for constructing and integrating scholarly and practitioner knowledge graphs (KGs). Using marketing as a testbed, AlignKG combines ontology-guided extraction, relation canonicalization, entity alignment, knowledge graph completion, and importance-weighted expert validation. Expert assessment of the evaluated ontology hierarchy…
- 2027-01-01 · **arXiv AI** · [What Expert Tasks Teach Inkling: Reinforcement Learning for Professional Work](<https://arxiv.org/abs/2612.49801>)
  - arXiv:2612.49801v1 Announce Type: new Abstract: Professional work often turns on a detail that the request does not mention, such as a line in a patient's chart that makes a routine discharge unsafe. We ask how far reinforcement learning (RL) on expert-written tasks improves a model at such work. We post-train Inkling 2 Small, an open-weight model, on 3,874 such tasks, one model each for healthcare, finance, and law and one for tax and accounting, with the reward computed from each task's expert rubric. On Dayjob, Surge's benchmark of long workplace assignments, an attempt passes if it meets…
- 2027-01-01 · **arXiv NLP** · [Overthinking Contagion Collapse: Finite-Budget Thinking-Mode Distillation Failure and Zero-Teacher RL Recovery](<https://arxiv.org/abs/2612.49677>)
  - arXiv:2612.49677v1 Announce Type: new Abstract: On-policy distillation (OPD) from larger reasoning teachers is widely expected to strengthen small language models. We audit short-horizon ($\<12\\%$ epoch), finite-budget (1k-4k tokens), strict-$\\langle/\\mathrm{think}\\rangle$ post-training on Qwen3 (0.6B-8B) and diagnose Overthinking Contagion Collapse under token-level Exact-RKL. Distilling a verbose 4B thinking teacher into 0.6B cuts MATH-500@2048 by 18-22 pp across Reverse-KL, Forward-KL, JSD, and closure-filtered OPD ($p\_{\\mathrm{H}}\<0.001$), pushing unclosed truncation from 55.0% to…
- 2027-01-01 · **arXiv AI** · [An Agent-Native Compliance Database: Verifiable Records, Erasure and Oversight for AI Agents under the EU AI Act, DORA and GDPR](<https://arxiv.org/abs/2612.49247>)
  - arXiv:2612.49247v1 Announce Type: new Abstract: Organisations that run AI agents in regulated work must keep automatic records of what the agents did (EU AI Act Art. 12), protect them against tampering and deletion (DORA), erase personal data on request (GDPR Art. 17), keep people in control of the agents (AI Act Art. 14), and report incidents on fixed clocks. This paper evaluates every core feature of ZizkaDB, an agent-native compliance database, against those obligations, with eleven experiments on the released software. Of 17 classes of change by a database writer, the server's own check…
- 2027-01-01 · **arXiv AI** · [Akili: Recognition of Prior Exposure Under Bounded Language Model Memory](<https://arxiv.org/abs/2612.49257>)
  - arXiv:2612.49257v1 Announce Type: new Abstract: When a language model cannot reproduce a fact, should it search its history or report that the user never supplied it? We formalize prior exposure as membership of an address in a context and separate it from exact recall of the associated value. We derive a storage comparison for idealized addresses and a break-even condition for retrieval under false denials. In preliminary experiments on synthetic English facts, linear probes distinguished supplied from absent facts after exact recall failed. With attention restricted in Qwen3.5-0.8B-Base,…
- 2027-01-01 · **arXiv NLP** · [Serbian Parliament 2013-2022: 2,150.7 Hours of Speech with the Time of Every Word and Every Letter](<https://arxiv.org/abs/2612.49429>)
  - arXiv:2612.49429v1 Announce Type: new Abstract: We present a set of 2,150.7 hours of Serbian parliamentary speech in 457,865 pieces, made from 419 sitting days of the National Assembly of the Republic of Serbia between 2013-08-30 and 2022-12-26. The set holds only days that are not in the Serbian ParlaSpeech corpus and keeps its columns, so the two can be used together. The text is the official stenographic record, or the text of ParlaMint for days whose record is not on the site of the Assembly. Text and sound are paired by the date of the sitting and aligned with the CAWN Etalon Aligner…
- 2027-01-01 · **arXiv NLP** · [Evaluation of Cooking Utensil Reasoning in Large Language Models](<https://arxiv.org/abs/2612.49832>)
  - arXiv:2612.49832v1 Announce Type: new Abstract: Large language models (LLMs) are increasingly being applied to cooking robots; however, cooking recipes contain information that is necessary for cooking but not stated explicitly, such as the utensils to be used and the intermediate states of ingredients produced in preceding steps. However, previous studies have mainly focused on reasoning regarding ingredients, and the ability of LLMs to infer cooking utensils has not been sufficiently evaluated. In this study, we constructed a new dataset and evaluated the baseline ability of LLMs to infer…
- 2027-01-01 · **arXiv AI** · [Cryomni: Cryo-EM Foundation Model Using Self-Supervised Learning](<https://arxiv.org/abs/2612.49778>)
  - arXiv:2612.49778v1 Announce Type: new Abstract: Cryo-electron microscopy (cryo-EM) density maps provide a common source of three-dimensional structural information for structure detection and automated model building, but most deep learning methods are developed for a specific downstream task or modeling workflow. How well representations learned from experimental density maps transfer across these tasks remains unclear. Here we present Cryomni, a cryo-EM foundation model that learns transferable representations of molecular structure directly from experimental density maps. Cryomni was…
- 2027-01-01 · **arXiv AI** · [On the reliability of introspective self-reports in language models](<https://arxiv.org/abs/2612.49305>)
  - arXiv:2612.49305v1 Announce Type: new Abstract: Language models can report on their internal states, but it is unclear whether these reports reflect internal representations, or expectations communicated via the prompt. This study evaluates the validity of these reports by comparing contrastive activation addition with norm-matched orthogonal sham interventions, and by independently manipulating textual expectations. The experiments are 4,232 evaluation trials and 24 replay trials, in six factorial blocks and a longer comparison of three model checkpoints over 50 additional topics. For the…
- 2027-01-01 · **arXiv AI** · [Qualified to audit: A multi-aspect human--agent framework for trustworthy artificial intelligence in engineering systems](<https://arxiv.org/abs/2612.49412>)
  - arXiv:2612.49412v1 Announce Type: new Abstract: Artificial intelligence (AI) plans maintenance and inspects infrastructure, yet engineering organizations cannot reliably audit AI systems after every change. Agents built on large language models (LLMs) could close this gap, but convincing findings are easily accepted, and missed faults stay invisible. We propose qualification-based AI auditing: as in non-destructive testing, an auditor earns authority by finding hidden faults. The framework assesses six aspects of trust (data, model, explanation, operation, oversight, and agent conduct) with…
- 2027-01-01 · **arXiv NLP** · [How Language Models Reconcile Grammatical Diversity with Shared Human Meaning](<https://arxiv.org/abs/2612.49388>)
  - arXiv:2612.49388v1 Announce Type: new Abstract: Distant languages often put two meanings under one word (colexification), such as moon/month, even when grammars differ. We ask whether 11 decoders of 5 model families build similar maps of 60 languages spanning 24 language families on six continents by word meaning (Concept), meaning with clause form (Subspace), and word position (Rhythm). Ancestry, contact, script, and subwords explain about a fifth of the distance variation, but model families share much of the rest: Concept agrees outside Indo-European, and Subspace tracks colexification…
- 2027-01-01 · **arXiv AI** · [Artifact-Driven Metadata Schema Development: A Human-in-the-Loop Methodology with Multimodal LLMs](<https://arxiv.org/abs/2612.49306>)
  - arXiv:2612.49306v1 Announce Type: new Abstract: Institutional documents present data in tables, charts, maps, and dashboards. In the absence of a suitable metadata schema for these data artifacts, systematic metadata extraction faces a bootstrapping problem: the descriptive fields must first be established by discovering and reconciling concepts across heterogeneous artifacts without a predefined structure to guide the process. We present an artifact-driven, human-in-the-loop methodology that develops an operational schema through explicit, evidence-preserving semantic transformations…

