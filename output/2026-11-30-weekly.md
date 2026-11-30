# Agentic Dev Bulletin — Weekly · 2026-11-30

_Covers 2026-11-30 13:05 → 2026-11-30 19:37 UTC · continues from 2026-11-30 · 23 stories from 34 candidates · curated by Claude (claude-opus-5-5)_

## TL;DR
- NVIDIA shows how to post-train Nemotron 3.5 Super VL with NeMo Gym and NeMo RL into a specialized computer-use agent for browser workflows. [1]
- Offensive agent tooling is real: Microsoft warns that ARTEX automates attacks up to privileged access, and researchers have already found RCE in ARTEX itself. [2][3]
- Anthropic&#39;s models are being pointed at security work: Mythos is available in GovCloud for US defenders, and Claude reportedly found a potential flaw in ML-KEM, Falcon and ML-DSA. [5][4]
- Compact open models keep landing, including Olmicro hybrid SLMs and Granite Docling V2 for document conversion. [9][8]
- Compliance tooling is arriving: AWS shows FLOPs tracking for EU AI Act requirements when fine-tuning on SageMaker AI. [10]
- Policy is weighing on the frontier: Anthropic delayed its next model&#39;s pretraining by six weeks as Amodei calls for laws to slow the frontier. [12]
## Trends every AI engineer should know
- **Agentic frameworks weaponized for offense, and defenses responding** _(growing, continuing since 2026-11-30)_: Microsoft warns that the ARTEX AI framework automates attacks from reconnaissance to privileged access, and researchers have published how they got RCE in ARTEX itself. On the defensive side, Anthropic&#39;s Mythos is now available to US public-sector defenders in GovCloud, and Claude reportedly found a potential flaw in post-quantum cryptography.
  **What to do:** Agent tooling now sits on both sides of security work. Threat-model your agents&#39; access to internal systems, and expect AI-assisted vulnerability discovery to speed up both patching and attacks. Evidence: [Industrial Cyber (via Google News)](https://news.google.com/rss/articles/CBMiyAFBVV95cUxNRGM5aGtqLU4wdU5ZeHNyR1VTVUdvUWdKcXkzODg3ejdzVFJJeWxlUzR2MkN3ZmNOUnluaVFacFVQMG9TcjEwUHV3Y3VUZDFOMkNhZTgxZmJJaGVQWTF0SE8yczZaMDQ1c2ZaQjk5bUxiaTRvS0E4bmxWaXdYakpKRGZoVzZ5MmE0RWxYRHhuLUwtdW9zcVdhTkFadmc2MVUzaWtTbmluNllLMzB2cUd5alY1U2d0ODl6T1RfakI3UUZkSWNUYUJUdQ?oc=5), [Hacker News](https://baldur.dk/blog/artex-go-hack-yourself/), [Hacker News](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud), [The Decoder](https://the-decoder.com/anthropic-reportedly-used-claude-to-find-a-potential-flaw-in-encryption-meant-to-withstand-future-quantum-computers/), [IT Brew (via Google News)](https://news.google.com/rss/articles/CBMibEFVX3lxTE1mWFpWczJKek1Jd0FuRjE3VFE3eExXV2J4bG5NLVVCTTZtR2s5MHo0RlNWelNidzktRkFlZFp4V0ZrWnBBTV9SWmZyc0c5azI2UUtNb2w1WDN3ZnJnb2NCeWVzUEllOXZPV1pZZA?oc=5)
- **Training-data consent and content licensing tighten** _(growing, new)_: Google reversed a controversial AI training policy after criticism and a law firm&#39;s investigation, and added a setting that lets users opt out of AI training while keeping their history. Apple is signing deals with news publishers for Siri AI while other AI companies face lawsuits over news content.
  **What to do:** Track the provenance and opt-out status of any data you use for fine-tuning or retrieval. Licensed sources are becoming the safer default. Evidence: [TechCrunch AI](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/), [Google AI Blog](https://blog.google/products-and-platforms/products/search/search-services-history-controls/), [TechCrunch AI](https://techcrunch.com/2026/11/30/apple-strikes-deals-with-news-publishers-to-make-siri-ai-more-useful/)
- **Regulation reaching frontier training and AI deals** _(emerging, new)_: Anthropic delayed pretraining its next model by six weeks while Amodei calls for laws to slow the frontier. South Korea clarified merger review for AI team hires, and AWS shows how to track fine-tuning FLOPs for EU AI Act compliance.
  **What to do:** Compliance is turning into engineering work. If you fine-tune models, instrument compute tracking and documentation now, and expect release timelines from frontier labs to be shaped by policy. Evidence: [TechCrunch AI](https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/), [CNBC (via Google News)](https://news.google.com/rss/articles/CBMiigFBVV95cUxNVWpFNzYzRW83NkRjOUtMbG9LcVREZFE5d3Z5UEdoaHZScHJvQUNPU1d4d1FNV2xmdFk0ejgtczFnallJb2dYMThLQVBUcnU1MHVreEREQTZseGwwdVo2SC1veTQ3RVoySk1nZTV1cnl6M2M4NUxnR2tUQkdQb3hhcXNMLWo1UWV6S0HSAY8BQVVfeXFMT2N2LWJReUNJcjVuQkdLcXlmREcybW1fbEdNNjBxWkoydlhvSENqa1RoVjRCek9ndnZQT0d5VVAwT213MVU0LVNnd0NsbEVlVW44N2Q3SUU3U1o3LUFPSmRaV2huRU81eUxjbEdBU0loRDFLcnd6R2lXWWF4RjBpSWMyUHdtR0dYNFAwMGlGSDg?oc=5), [Superpower Daily (via Google News)](https://news.google.com/rss/articles/CBMisAFBVV95cUxNeDNjM2dPTzQzNkcxRFBZRlRKNmg0ajE2anY2cDF1dmZPWkJXeEtpMmdsa0pZcXByTG13OFRzZUhVSzBoRXNKbmVCaDZPczlleENnYm9KNEo5aWVrVVRmOTlqejItZ2kxcWw1Q1gzQU93OWJid18yNE96R21UQ2xJNG85N3dJUjlRMzBKSmlscUJmOGdQN3lhSWNObEY3Rldaa2M3RFBCRkI5cDFXWWE2ZA?oc=5), [PYMNTS.com (via Google News)](https://news.google.com/rss/articles/CBMipAFBVV95cUxOODFLbEpwUTBUM0dtVnl1SGlrTzJqSmxWMDc1SjZhMDJ5M24zdjFCRHVvcDByczZOTWRnNmREYjREUF94UmF4REljZVhzYkFtaFBWUjV3cVk3Wl9Jd1JuTERLRWpsazY0dFZDbnFKNlYwU1BjX21mdE9MTnNTOEkxdjhKWkk4MFNnTE9iVl9IRUsxTWlMUXVaMlRDT1dYVVNLVGYxZA?oc=5), [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/navigating-eu-ai-act-requirements-for-llm-fine-tuning-on-amazon-sagemaker-ai/)
- **AI compute supply chain under control and competition** _(growing, new)_: Nvidia is adding hires and tracking requirements to fight chip smuggling, and Gigabyte says servers reportedly found in China were shipped to a Malaysian customer. Amazon meanwhile plans to sell Trainium chips directly to outside data centers starting in late 2027.
  **What to do:** Hardware availability and vendor choice for self-hosted inference may shift over the next couple of years, so avoid hard lock-in to a single accelerator stack. Evidence: [TechCrunch AI](https://techcrunch.com/2026/11/30/nvidia-tightens-chip-controls-with-new-hires-and-tracking-requirements/), [TechCrunch AI](https://techcrunch.com/2026/11/30/taiwans-gigabyte-says-nvidia-server-reportedly-in-china-was-shipped-to-malaysia/), [The Decoder](https://the-decoder.com/amazon-plans-to-sell-its-trainium-ai-chips-directly-to-outside-data-centers-starting-in-late-2027/)
- **Compact specialized models for agent and document workloads** _(growing, new)_: Hugging Face introduced Olmicro small hybrid models and IBM released Granite Docling V2 compact VLMs for document conversion. NVIDIA published a recipe for post-training Nemotron 3.5 Super VL into a specialized computer-use agent.
  **What to do:** For narrow agent tasks such as document parsing or browser workflows, small or post-trained specialist models can stand in for expensive general frontier models. Evidence: [Hugging Face Blog](https://huggingface.co/blog/allenai/olmicro), [Hugging Face Blog](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models), [NVIDIA Developer](https://developer.nvidia.com/blog/post-train-nvidia-nemotron-3-5-super-vl-for-specialized-computer-use-agents/)
## 1 · Language models & agentic platforms
- The top of the price table is crowded at $8 input / $40 output per million tokens: GPT-6.2 Astra, GPT-6.2 Astra Pro and Claude Fable 5.2 all list that price. Context is 1,050,000 tokens for the GPT-6.2 models and 1,000,000 for Claude Fable 5.2.
- The budget tier is extremely cheap: DeepSeek V4.1 Flash lists $0.051 input / $0.567 output per million tokens, Claude Haiku 5.5 $0.10 / $0.50, and Nemotron 3.5 Super VL (the model in NVIDIA&#39;s computer-use tutorial) $0.15 / $0.45.
- Kimi K3.1 Pro has a lopsided price: $0.253 input but $8.8 output per million tokens. Output-heavy agent loops will cost far more than its input price suggests.
- It was a quiet release week for frameworks: only CrewAI (1.15.47) and OpenAI Agents SDK (v0.26.1) shipped one release each, plus two llama.cpp builds. Star deltas sat between -1 and +1.
- Granite Docling V2 is already on the HF trending VLM list in two sizes, granite-docling-v2-2b (2.68B) and granite-docling-v2-500m (0.58B).

### API models — newest per provider ([OpenRouter](https://openrouter.ai/models))

| Model | Released | Context | $ in /1M | $ out /1M | Caps |
|---|---|---:|---:|---:|---|
| [Mistral: Pixtral Large 2502](https://openrouter.ai/mistralai/pixtral-large-2502) | 2026-11-20 | 125K | $2.00 | $6.00 | vision |
| [Google: Gemini 4 Neon](https://openrouter.ai/google/gemini-4-neon) | 2026-11-18 | 1M | $3.00 | $15.00 | tools, vision, reasoning |
| [OpenAI: GPT-6.2 Astra Pro](https://openrouter.ai/openai/gpt-6.2-astra-pro) | 2026-11-17 | 1.05M | $8.00 | $40.00 | tools, vision, reasoning |
| [OpenAI: GPT-6.2 Astra](https://openrouter.ai/openai/gpt-6.2-astra) | 2026-11-17 | 1.05M | $8.00 | $40.00 | tools, vision, reasoning |
| [Qwen: Qwen4 Max](https://openrouter.ai/qwen/qwen4-max) | 2026-11-16 | 1M | $1.43 | $4.28 | tools, vision, reasoning |
| [Google: Gemini 4 Hydrogen](https://openrouter.ai/google/gemini-4-hydrogen) | 2026-11-12 | 1M | $1.50 | $7.50 | tools, vision, reasoning |
| [Anthropic: Claude Fable 5.2](https://openrouter.ai/anthropic/claude-fable-5.2) | 2026-11-09 | 1M | $8.00 | $40.00 | tools, vision, reasoning |
| [Z.ai: GLM 5.3 FlashX Legal](https://openrouter.ai/z-ai/glm-5.3-flashx-legal) | 2026-11-02 | 1M | $0.37 | $1.25 | tools, vision, reasoning |
| [MoonshotAI: Kimi K3.1 Pro](https://openrouter.ai/moonshotai/kimi-k3.1-pro) | 2026-10-23 | 1M | $0.25 | $8.80 | tools, vision, reasoning |
| [DeepSeek: DeepSeek V4.1 Flash 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017) | 2026-10-17 | 1M | $0.15 | $0.60 | tools, vision, reasoning |
| [NVIDIA: Nemotron 3.5 Super VL](https://openrouter.ai/nvidia/nemotron-3.5-super-vl) | 2026-10-15 | 1M | $0.15 | $0.45 | tools, vision, reasoning |
| [Anthropic: Claude Haiku 5.5](https://openrouter.ai/anthropic/claude-haiku-5.5) | 2026-10-07 | 1M | $0.10 | $0.50 | tools, vision, reasoning |
| [Mistral: Mistral Large 4](https://openrouter.ai/mistralai/mistral-large-4-0) | 2026-10-06 | 1M | $0.70 | $2.10 | tools, vision, reasoning |
| [Z.ai: GLM 5.3 Prime](https://openrouter.ai/z-ai/glm-5.3-prime) | 2026-09-23 | 1M | $1.68 | $5.28 | tools, reasoning |
| [Qwen: Qwen3.8 Max Prime](https://openrouter.ai/qwen/qwen3.8-max-prime) | 2026-09-23 | 1M | $4.00 | $12.00 | tools, vision, reasoning |
| [Cohere: Command A+](https://openrouter.ai/cohere/command-a-plus) | 2026-09-22 | 192K | $0.30 | $1.50 | tools, vision, reasoning |
| [SpaceXSI: Grok 4.7](https://openrouter.ai/x-ai/grok-4.7) | 2026-09-21 | 500K | $2.00 | $6.00 | tools, vision, reasoning |
| [DeepSeek: DeepSeek V4.1 Flash](https://openrouter.ai/deepseek/deepseek-v4.1-flash) | 2026-09-10 | 1M | $0.051 | $0.57 | tools, vision, reasoning |
| [SpaceXSI: Grok 4.6](https://openrouter.ai/x-ai/grok-4.6) | 2026-08-12 | 500K | $2.00 | $6.00 | tools, vision, reasoning |
| [NVIDIA: Nemotron 3.5 Lightning](https://openrouter.ai/nvidia/nemotron-3.5-lightning) | 2026-08-11 | 1M | $0.070 | $0.20 | tools, reasoning |
| [MoonshotAI: Kimi K3](https://openrouter.ai/moonshotai/kimi-k3) | 2026-07-16 | 1M | $0.19 | $16.00 | tools, vision, reasoning |
| [Amazon: Nova 2 Lite](https://openrouter.ai/amazon/nova-2-lite-v1) | 2025-12-02 | 1M | $0.30 | $2.50 | tools, vision, reasoning |


### Trending open-weight models ([Hugging Face](https://huggingface.co/models?sort=trending))
- **SLMs:** [Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct) (8.03B), [TwIL-8B](https://huggingface.co/webAI-Official/TwIL-8B) (8.79B), [voltron-1.1-mini](https://huggingface.co/Akahsizrr/voltron-1.1-mini) (1.99B), [Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) (3.21B), [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B) (1.73B)
- **LLMs:** [ERNIE-5.5-Flash-Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) (299.56B), [Raon-1-mini](https://huggingface.co/KRAFTON/Raon-1-mini) (28.78B), [Xing4.1-Preview-NVFP4](https://huggingface.co/XingChen-AGI/Xing4.1-Preview-NVFP4) (144.01B), [GigaChat4-708B-A41B](https://huggingface.co/ai-sage/GigaChat4-708B-A41B) (710.24B), [Kolibri-1.1](https://huggingface.co/Aleph-Alpha/Kolibri-1.1) (75.11B)
- **VLMs:** [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) (26.39B), [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) (27.78B), [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) (763.21B), [SenseNova-Loop-9B](https://huggingface.co/sensenova/SenseNova-Loop-9B) (9.66B), [OCRia-1](https://huggingface.co/llamaindex/OCRia-1) (5.17B)

### Agentic frameworks & inference stacks

| Project | Stars | Δ | Latest release | Released |
|---|---:|---:|---|---|
| [Ollama](https://github.com/ollama/ollama) | 188.6k | +0 | [v0.40.19](https://github.com/ollama/ollama/releases/tag/v0.40.19) | 4d ago |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 136.8k | +1 | [b12867](https://github.com/ggml-org/llama.cpp/releases/tag/b12867) | today |
| [vLLM](https://github.com/vllm-project/vllm) | 97.9k | +1 | [v0.34.0](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) | 13d ago |
| [AutoGen](https://github.com/microsoft/autogen) | 62.0k | -1 | [python-v0.7.5](https://github.com/microsoft/autogen/releases/tag/python-v0.7.5) | 426d ago |
| [CrewAI](https://github.com/crewAIInc/crewAI) | 61.4k | -1 | [1.15.47](https://github.com/crewAIInc/crewAI/releases/tag/1.15.47) | today |
| [LlamaIndex](https://github.com/run-llama/llama_index) | 53.1k | -1 | [v0.14.26](https://github.com/run-llama/llama_index/releases/tag/v0.14.26) | 16d ago |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 45.6k | +0 | [cli==0.4.44](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.4.44) | 4d ago |
| [Agno](https://github.com/agno-agi/agno) | 43.3k | +0 | [v3.2.1](https://github.com/agno-agi/agno/releases/tag/v3.2.1) | 13d ago |
| [DSPy](https://github.com/stanfordnlp/dspy) | 39.3k | +0 | [3.5.0](https://github.com/stanfordnlp/dspy/releases/tag/3.5.0) | 20d ago |
| [SGLang](https://github.com/sgl-project/sglang) | 39.2k | +0 | [v0.5.23](https://github.com/sgl-project/sglang/releases/tag/v0.5.23) | 27d ago |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | 31.0k | +1 | [v0.26.1](https://github.com/openai/openai-agents-python/releases/tag/v0.26.1) | today |
| [smolagents](https://github.com/huggingface/smolagents) | 30.6k | +0 | [v1.26.0](https://github.com/huggingface/smolagents/releases/tag/v1.26.0) | 185d ago |
| [Mastra](https://github.com/mastra-ai/mastra) | 29.9k | +1 | [@mastra/core@1.86.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.86.0) | 5d ago |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | 25.0k | +0 | [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) | 58d ago |
| [Google ADK](https://github.com/google/adk-python) | 22.5k | +0 | [v2.15.1](https://github.com/google/adk-python/releases/tag/v2.15.1) | 5d ago |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | 21.5k | +0 | [v2.77.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) | 2d ago |
| [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) | 8.7k | +1 | [v0.2.189](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.189) | 5d ago |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | 5 | +0 | [python-1.26.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.26.0) | 17d ago |

## 2 · Top 23 stories

### 1. [NVIDIA tutorial: post-train Nemotron 3.5 Super VL for computer-use agents](https://developer.nvidia.com/blog/post-train-nvidia-nemotron-3-5-super-vl-for-specialized-computer-use-agents/)
**▲ High impact** · `practice` · next step: _try it_ · 30 Nov

NVIDIA walks through training Nemotron 3.5 Super VL on a browser workflow using NeMo Gym and NeMo RL. It then measures where the model&#39;s behavior changes, focusing on what computer-use agents need to understand.

**Why it matters to you:** If a general VLM struggles with your browser automation, this is a concrete RL post-training path to a specialist agent. It also shows a before/after evaluation pattern you can reuse for your own agents.

Sources: [NVIDIA Developer](https://developer.nvidia.com/blog/post-train-nvidia-nemotron-3-5-super-vl-for-specialized-computer-use-agents/)

### 2. [Microsoft warns ARTEX AI framework automates attacks up to privileged access](https://news.google.com/rss/articles/CBMiyAFBVV95cUxNRGM5aGtqLU4wdU5ZeHNyR1VTVUdvUWdKcXkzODg3ejdzVFJJeWxlUzR2MkN3ZmNOUnluaVFacFVQMG9TcjEwUHV3Y3VUZDFOMkNhZTgxZmJJaGVQWTF0SE8yczZaMDQ1c2ZaQjk5bUxiaTRvS0E4bmxWaXdYakpKRGZoVzZ5MmE0RWxYRHhuLUwtdW9zcVdhTkFadmc2MVUzaWtTbmluNllLMzB2cUd5alY1U2d0ODl6T1RfakI3UUZkSWNUYUJUdQ?oc=5)
**▲ High impact** · `safety-policy` · next step: _review security_ · 30 Nov

Industrial Cyber reports that Microsoft has warned about ARTEX, an AI framework that automates cyberattacks from reconnaissance through to privileged access. Only the headline is available.

**Why it matters to you:** Agentic attack chains shrink the window between recon and escalation. Review the credentials and network reach your own agents and internal tools expose.

Sources: [Industrial Cyber (via Google News)](https://news.google.com/rss/articles/CBMiyAFBVV95cUxNRGM5aGtqLU4wdU5ZeHNyR1VTVUdvUWdKcXkzODg3ejdzVFJJeWxlUzR2MkN3ZmNOUnluaVFacFVQMG9TcjEwUHV3Y3VUZDFOMkNhZTgxZmJJaGVQWTF0SE8yczZaMDQ1c2ZaQjk5bUxiaTRvS0E4bmxWaXdYakpKRGZoVzZ5MmE0RWxYRHhuLUwtdW9zcVdhTkFadmc2MVUzaWtTbmluNllLMzB2cUd5alY1U2d0ODl6T1RfakI3UUZkSWNUYUJUdQ?oc=5)

### 3. [Researchers detail remote code execution in the ARTEX framework](https://baldur.dk/blog/artex-go-hack-yourself/)
**● Medium impact** · `safety-policy` · next step: _read_ · 30 Nov

This is a Hacker News discussion (43 points) of a write-up titled &#34;How we got RCE in ARTEX&#34;. No further details are included in the source text.

**Why it matters to you:** Even offensive agent frameworks carry exploitable bugs. Treat any third-party agent framework you run as untrusted code and sandbox it.

Sources: [Hacker News discussion](https://news.ycombinator.com/item?id=50702913) · [baldur.dk](https://baldur.dk/blog/artex-go-hack-yourself/)

### 4. [Claude reportedly found a potential flaw in lattice-based post-quantum crypto](https://the-decoder.com/anthropic-reportedly-used-claude-to-find-a-potential-flaw-in-encryption-meant-to-withstand-future-quantum-computers/)
**● Medium impact** · `safety-policy` · next step: _watch_ · 30 Nov

According to cryptography researcher Nadim Kobeissi, Anthropic&#39;s Claude found a vulnerability in lattice-based post-quantum encryption affecting ML-KEM, Falcon and ML-DSA. For now the result only concerns quantum computers.

**Why it matters to you:** It is a sign that LLM-driven vulnerability research is reaching deep cryptography. Track advisories if you are migrating to PQC libraries, but there is no immediate classical-attack risk according to the report.

Sources: [The Decoder](https://the-decoder.com/anthropic-reportedly-used-claude-to-find-a-potential-flaw-in-encryption-meant-to-withstand-future-quantum-computers/)

### 5. [Anthropic&#39;s Mythos now available to US public-sector cyberdefenders in GovCloud](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)
**● Medium impact** · `platforms` · next step: _read_ · 30 Nov

This is a Hacker News discussion (93 points, 39 comments) of an announcement that US public-sector cyberdefenders can use Mythos to find vulnerabilities in GovCloud.

**Why it matters to you:** AI-assisted vulnerability finding is moving into regulated government environments. If you build security agents for the public sector, GovCloud availability changes what is deployable.

Sources: [Hacker News discussion](https://news.ycombinator.com/item?id=50701430) · [claude.com](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)

### 6. [DoorDash cuts LLM search costs by 98% without losing accuracy](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/)
**● Medium impact** · `practice` · next step: _read_ · 30 Nov

This is a Hacker News discussion (50 points) of a DoorDash engineering post claiming a 98% reduction in LLM search costs without an accuracy loss. Technique details are not included in the source text.

**Why it matters to you:** It is a production case study in cost optimization. Worth reading before you scale any LLM-in-the-loop search or retrieval feature.

Sources: [Hacker News discussion](https://news.ycombinator.com/item?id=50703563) · [careersatdoordash.com](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/)

### 7. [IT Brew: AI agents pose risks to internal systems, can government help?](https://news.google.com/rss/articles/CBMibEFVX3lxTE1mWFpWczJKek1Jd0FuRjE3VFE3eExXV2J4bG5NLVVCTTZtR2s5MHo0RlNWelNidzktRkFlZFp4V0ZrWnBBTV9SWmZyc0c5azI2UUtNb2w1WDN3ZnJnb2NCeWVzUEllOXZPV1pZZA?oc=5)
**○ Low impact** · `safety-policy` · next step: _read_ · 30 Nov

An IT Brew article about the risks AI agents pose to internal systems and whether government can help. Only the headline is available.

**Why it matters to you:** It reflects growing pressure for guardrails on agent access to internal systems. Least-privilege tool design is becoming an expectation, not a nicety.

Sources: [IT Brew (via Google News)](https://news.google.com/rss/articles/CBMibEFVX3lxTE1mWFpWczJKek1Jd0FuRjE3VFE3eExXV2J4bG5NLVVCTTZtR2s5MHo0RlNWelNidzktRkFlZFp4V0ZrWnBBTV9SWmZyc0c5azI2UUtNb2w1WDN3ZnJnb2NCeWVzUEllOXZPV1pZZA?oc=5)

### 8. [Granite Docling V2: compact VLMs for end-to-end document conversion](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models)
**● Medium impact** · `open-models` · next step: _evaluate_ · 30 Nov

A Hugging Face blog post introduces Granite Docling V2, compact vision-language models for end-to-end document conversion. The candidate text gives no further details.

**Why it matters to you:** Small document-conversion VLMs can replace brittle OCR-plus-parsing pipelines in RAG ingestion at low cost. Evaluate one on your own documents.

Sources: [Hugging Face Blog](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models)

### 9. [Olmicro: small, efficient hybrid models built in the open](https://huggingface.co/blog/allenai/olmicro)
**● Medium impact** · `open-models` · next step: _evaluate_ · 30 Nov

A Hugging Face blog post introduces Olmicro, a family of small, efficient hybrid models built in the open. The candidate text gives no further details.

**Why it matters to you:** Open small models are candidates for on-device or low-cost agent subtasks. Check their fit for routing or classification steps.

Sources: [Hugging Face Blog](https://huggingface.co/blog/allenai/olmicro)

### 10. [AWS: tracking fine-tuning FLOPs for EU AI Act compliance on SageMaker](https://aws.amazon.com/blogs/machine-learning/navigating-eu-ai-act-requirements-for-llm-fine-tuning-on-amazon-sagemaker-ai/)
**● Medium impact** · `safety-policy` · next step: _read_ · 30 Nov

AWS shows how to set up FLOPs tracking during LLM fine-tuning with the open-source Fine-Tuning FLOPs Meter toolkit on SageMaker AI. A single configuration flag determines compliance status and generates audit-ready documentation.

**Why it matters to you:** If you fine-tune models for EU deployment, instrumenting compute now saves painful retroactive audits later.

Sources: [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/navigating-eu-ai-act-requirements-for-llm-fine-tuning-on-amazon-sagemaker-ai/)

### 11. [Amazon launches AI-native Docs, Sheets and Slides with Quick agents](https://techcrunch.com/2026/11/30/amazon-launches-ai-native-docs-sheets-and-slides-to-challenge-microsoft-and-google/)
**○ Low impact** · `platforms` · next step: _watch_ · 30 Nov

Amazon is launching AI-native document, spreadsheet and presentation tools to challenge Microsoft and Google. AWS says the agents inside the tools, dubbed Quick, can play an active role in them.

**Why it matters to you:** Another major platform is embedding agents directly into productivity software. Watch whether it exposes integration points your agents can use.

Sources: [TechCrunch AI](https://techcrunch.com/2026/11/30/amazon-launches-ai-native-docs-sheets-and-slides-to-challenge-microsoft-and-google/)

### 12. [Anthropic delays next model&#39;s pretraining six weeks; Amodei calls for frontier laws](https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/)
**● Medium impact** · `industry` · next step: _watch_ · 30 Nov

Anthropic has delayed pretraining its next model by six weeks while Amodei calls for laws to slow the frontier. Critics argue that the company&#39;s lobbying and a leaked draft bill tell a different story.

**Why it matters to you:** Don&#39;t build your roadmap around an imminent next Claude generation. Plan on current models for now.

Sources: [TechCrunch AI](https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/)

### 13. [WSJ: Anthropic&#39;s Claude output can be installed as software](https://news.google.com/rss/articles/CBMimgFBVV95cUxNLUJxLW9ZUWtVc0pTOVo1N3NOOExIUU5SQXJmQ2tsMEJOek4zdmFjWHFLM25FWW1scWRSaThpYkFhSjBaYVRYUmFzWFUwcW8tck1hellEMDRvTGN4TFlLemFCZ1FLellGRDZhSlFHWU1zUXQtdmw5SWI5UmlEcTJRVUpISENrMHVZZExSalJSLVBMMTdONk9yeGtB?oc=5)
**○ Low impact** · `platforms` · next step: _read_ · 30 Nov

A WSJ article reports that output from Anthropic&#39;s Claude can be installed as software. Only the headline is available.

**Why it matters to you:** If generated artifacts become installable software, review supply-chain and code-signing practices for anything your agents produce.

Sources: [WSJ (via Google News)](https://news.google.com/rss/articles/CBMimgFBVV95cUxNLUJxLW9ZUWtVc0pTOVo1N3NOOExIUU5SQXJmQ2tsMEJOek4zdmFjWHFLM25FWW1scWRSaThpYkFhSjBaYVRYUmFzWFUwcW8tck1hellEMDRvTGN4TFlLemFCZ1FLellGRDZhSlFHWU1zUXQtdmw5SWI5UmlEcTJRVUpISENrMHVZZExSalJSLVBMMTdONk9yeGtB?oc=5)

### 14. [Google backtracks on controversial AI training policy](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/)
**○ Low impact** · `safety-policy` · next step: _read_ · 30 Nov

Google reversed an AI training policy after criticism from consumer advocates and a law firm&#39;s investigation. Relatedly, a new setting lets users opt out of AI training while keeping their Search, Maps and Shopping history.

**Why it matters to you:** User-data consent for training is under scrutiny. Audit your own pipelines for opt-out handling.

Sources: [TechCrunch AI](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/)

### 15. [Google adds a setting to opt out of AI training while keeping history](https://blog.google/products-and-platforms/products/search/search-services-history-controls/)
**○ Low impact** · `safety-policy` · next step: _read_ · 30 Nov

Google is rolling out a model training control for Search Services History. It lets users opt out of AI training while keeping their Search, Maps and Shopping history.

**Why it matters to you:** It sets a precedent for separating data retention from training use, a pattern worth copying in your own products.

Sources: [Google AI Blog](https://blog.google/products-and-platforms/products/search/search-services-history-controls/)

### 16. [AutoFA: Towards Targeted AI Improvement](https://huggingface.co/blog/nvidia/autofa)
**○ Low impact** · `research` · next step: _read_ · 30 Nov

A Hugging Face blog post titled &#34;AutoFA: Towards Targeted AI Improvement&#34;. The candidate text gives no further details.

**Why it matters to you:** Targeted model improvement methods could help fix specific agent failure modes without full retraining. Skim it to see whether it applies to you.

Sources: [Hugging Face Blog](https://huggingface.co/blog/nvidia/autofa)

### 17. [Amazon to sell Trainium chips to outside data centers from late 2027](https://the-decoder.com/amazon-plans-to-sell-its-trainium-ai-chips-directly-to-outside-data-centers-starting-in-late-2027/)
**○ Low impact** · `infra` · next step: _watch_ · 30 Nov

Amazon plans to sell its own AI chips directly to other companies, starting in late 2027, to compete with Nvidia, AMD and Google.

**Why it matters to you:** Accelerator choice for self-hosted inference could widen. Keep serving stacks portable across hardware.

Sources: [The Decoder](https://the-decoder.com/amazon-plans-to-sell-its-trainium-ai-chips-directly-to-outside-data-centers-starting-in-late-2027/)

### 18. [Nvidia tightens chip controls with new hires and tracking requirements](https://techcrunch.com/2026/11/30/nvidia-tightens-chip-controls-with-new-hires-and-tracking-requirements/)
**○ Low impact** · `industry` · next step: _watch_ · 30 Nov

Nvidia is adding hires and tracking requirements to combat smuggling and diversion of its chips. The company says it looks forward to working with Congress and the Administration. Separately, Gigabyte says servers reportedly found in China were shipped to a Malaysian customer.

**Why it matters to you:** Export enforcement may add friction to GPU procurement and resale in some regions.

Sources: [TechCrunch AI](https://techcrunch.com/2026/11/30/nvidia-tightens-chip-controls-with-new-hires-and-tracking-requirements/)

### 19. [South Korea clarifies when AI team hires require merger review](https://news.google.com/rss/articles/CBMisAFBVV95cUxNeDNjM2dPTzQzNkcxRFBZRlRKNmg0ajE2anY2cDF1dmZPWkJXeEtpMmdsa0pZcXByTG13OFRzZUhVSzBoRXNKbmVCaDZPczlleENnYm9KNEo5aWVrVVRmOTlqejItZ2kxcWw1Q1gzQU93OWJid18yNE96R21UQ2xJNG85N3dJUjlRMzBKSmlscUJmOGdQN3lhSWNObEY3Rldaa2M3RFBCRkI5cDFXWWE2ZA?oc=5)
**○ Low impact** · `safety-policy` · next step: _watch_ · 30 Nov

South Korea has clarified when hiring an AI startup&#39;s team requires merger review. Other coverage describes it as tighter oversight of AI talent-acquisition deals. Only headlines are available.

**Why it matters to you:** Acqui-hire-style deals for AI teams face more regulatory scrutiny, which may affect the startups and tools you depend on.

Sources: [Superpower Daily (via Google News)](https://news.google.com/rss/articles/CBMisAFBVV95cUxNeDNjM2dPTzQzNkcxRFBZRlRKNmg0ajE2anY2cDF1dmZPWkJXeEtpMmdsa0pZcXByTG13OFRzZUhVSzBoRXNKbmVCaDZPczlleENnYm9KNEo5aWVrVVRmOTlqejItZ2kxcWw1Q1gzQU93OWJid18yNE96R21UQ2xJNG85N3dJUjlRMzBKSmlscUJmOGdQN3lhSWNObEY3Rldaa2M3RFBCRkI5cDFXWWE2ZA?oc=5)

### 20. [Apple signs news publisher deals to improve Siri AI](https://techcrunch.com/2026/11/30/apple-strikes-deals-with-news-publishers-to-make-siri-ai-more-useful/)
**○ Low impact** · `industry` · next step: _watch_ · 30 Nov

Apple is forging partnerships with major media brands and local outlets for Siri AI, while other AI companies face lawsuits over their use of news content.

**Why it matters to you:** Licensed content is becoming the norm for grounding assistants in news. Check the licensing of any news sources in your RAG corpora.

Sources: [TechCrunch AI](https://techcrunch.com/2026/11/30/apple-strikes-deals-with-news-publishers-to-make-siri-ai-more-useful/)

### 21. [Author cleared via drafts and emails after AI detector got it wrong](https://the-decoder.com/clearing-an-accused-author-took-early-drafts-emails-and-interviews-after-an-ai-detector-got-it-wrong/)
**○ Low impact** · `community` · next step: _read_ · 30 Nov

The Caine Prize committee cleared author Simbarashe Kundizeza after allegations that his work was AI-generated. It relied on metadata, draft timestamps and email correspondence rather than AI detectors like Pangram. Kundizeza said the process reversed the burden of proof.

**Why it matters to you:** Don&#39;t ship AI-detector scores as authoritative decisions. Design workflows around provenance evidence instead.

Sources: [The Decoder](https://the-decoder.com/clearing-an-accused-author-took-early-drafts-emails-and-interviews-after-an-ai-detector-got-it-wrong/)

### 22. [Google and Molecule.one use AI to discover a commercially relevant reaction](https://techcrunch.com/2026/11/30/new-ai-driven-chemistry-discovery-points-the-way-to-alien-science/)
**○ Low impact** · `research` · next step: _read_ · 30 Nov

Google and Molecule.one used AI to discover a commercially relevant chemical reaction. The result points to automated laboratories that could upend drug discovery and materials science.

**Why it matters to you:** It is an example of AI-driven discovery loops in science, relevant if you build agents that orchestrate lab or simulation tools.

Sources: [TechCrunch AI](https://techcrunch.com/2026/11/30/new-ai-driven-chemistry-discovery-points-the-way-to-alien-science/)

### 23. [Uncovering Hidden TCP Throttling in the Linux Kernel](https://www.cdn77.com/blog/debugging-nginx-linux-contribution)
**○ Low impact** · `infra` · next step: _read_ · 30 Nov

Hacker News discussion: 223 points, 26 comments.

**Why it matters to you:** If streaming LLM responses or model downloads are unexpectedly slow on Linux hosts, kernel-level throttling is worth ruling out.

Sources: [Hacker News discussion](https://news.ycombinator.com/item?id=50699391) · [cdn77.com](https://www.cdn77.com/blog/debugging-nginx-linux-contribution)
## Startup buzz
- **● Reported** · funding · Nuvacore: Eight months old and already worth $2.2B: TechCrunch reports that next-gen CPU startup Nuvacore raised a $200 million Series A led by Coatue. ([TechCrunch AI](https://techcrunch.com/2026/11/30/next-gen-cpu-startup-nuvacore-hits-2-2b-valuation/))
- **● Reported** · rumor · Decagon: The Information reports that AI customer-support startup Decagon is testing investor interest at a $6 billion valuation and is also fielding acquisition interest. ([The Information (via Google News)](https://news.google.com/rss/articles/CBMi6AFBVV95cUxOeVJjTHNMLV9YMFY2Sm5xdnBmOGx6bUhxQnJpdXR0YnRWLUFCX252ejd6MVpXYWFxQWxpdERmRjY0azhFYUtaNWJPeDdkbW0wbktzQlYxYWFPajREMnZIVGt3NnJESDFTVUVnM3c0RERNdlN5dUtSdFNBOFlTTnI4SWtOQjJjZWx6WjFiV3BhclhOQi1aTEtnSnNSV3RsSmJjUUFPaTZyNnp2bDVMWXJyR0Rib01LcGRqSGRXSTB4c0RiakFndVVfUTA2ZU9XcWxJdFVxaS1yc0wzeW4xMUEyNGFwT3pjX0JN?oc=5))
- **● Reported** · funding · Supertake: Finextra Research reports that AI investment startup Supertake has raised $20m. ([Finextra Research (via Google News)](https://news.google.com/rss/articles/CBMijgFBVV95cUxQN3BJQXNoRkdoWm8tbThYN2hpQXIxOXZGZDV6cHRPb0k1RVlSbTNJdHJtMTdZOFFoNWhrNVhIS3NLOXlzTzZDOE5NckhYZUpEMzRNbnRfV0RESk9YT3BYbkFMaFlESmxZWnVrN1c3Nmg0OTExSVdjQnFsTkFSQ0o4V3piVXNSMGR6SDY1Qm5n?oc=5))
- **● Reported** · funding · Gongqing: Dealroom reports that industrial-AI startup Gongqing closed a $1.5M angel round. ([Dealroom (via Google News)](https://news.google.com/rss/articles/CBMikgFBVV95cUxPQlU5Q1dRSEVrY2V0YWJ2V0lOZnJ0NUpJT29Wa2lfbWhaaTBnbWE0ZWxBSkpVUmEtbU53MGJkclVVU0dSendYbkt3TVhGaGIzc21scVhSTlFHcGEyVmpjZC1VMWl0ZndYMnpaN09uNWYyRlYzUWZ2aGIzVUZ0OUM5ZE9GS0dNdk5zTU0tM3NhZ0Fvdw?oc=5))
- **● Reported** · launch · Caelus Space: TechCrunch profiles Caelus Space, which uses AI and satellite images to spot tiny structural shifts that could signal building and bridge collapses. ([TechCrunch AI](https://techcrunch.com/2026/11/30/this-startup-uses-ai-to-predict-building-and-bridge-collapses-from-space/))
- **● Reported** · legal · South Korean AI startups: Acqui-hire planners, take note. Superpower Daily reports that South Korea has clarified when hiring an AI startup&#39;s team triggers merger review, and PYMNTS frames it as tighter oversight. ([Superpower Daily (via Google News)](https://news.google.com/rss/articles/CBMisAFBVV95cUxNeDNjM2dPTzQzNkcxRFBZRlRKNmg0ajE2anY2cDF1dmZPWkJXeEtpMmdsa0pZcXByTG13OFRzZUhVSzBoRXNKbmVCaDZPczlleENnYm9KNEo5aWVrVVRmOTlqejItZ2kxcWw1Q1gzQU93OWJid18yNE96R21UQ2xJNG85N3dJUjlRMzBKSmlscUJmOGdQN3lhSWNObEY3Rldaa2M3RFBCRkI5cDFXWWE2ZA?oc=5))

## Weekly quiz
1. Which NVIDIA tools does the tutorial use to post-train Nemotron 3.5 Super VL on a browser workflow?
   - A) NeMo Gym and NeMo RL
   - B) TensorRT-LLM and Triton
   - C) NIM and Riva
   - D) cuDNN and RAPIDS
2. In the AWS EU AI Act walkthrough, what does the open-source Fine-Tuning FLOPs Meter track during fine-tuning?
   - A) GPU temperature
   - B) Training FLOPs, used to determine compliance status
   - C) Token-level toxicity
   - D) Dataset licensing
3. How did the Caine Prize committee clear the author accused of AI-generated writing?
   - A) By relying on the Pangram AI detector
   - B) Through metadata, timestamps of early drafts and email correspondence
   - C) By running a watermark check
   - D) By asking the author to rewrite the piece live
4. What does AWS call the AI agents inside its new Docs, Sheets and Slides tools?
   - A) Q Agents
   - B) Bedrock Assist
   - C) Quick
   - D) Nova Office
5. Per Microsoft&#39;s warning, what does the ARTEX AI framework automate?
   - A) Code review for pull requests
   - B) Cyberattacks from reconnaissance through to privileged access
   - C) Customer-support ticket routing
   - D) Model fine-tuning pipelines

<details><summary>Answers</summary>

1. **A**: The guide pairs NeMo Gym environments with NeMo RL training to specialize a VLM for computer-use agents, then measures where its behavior changes.
2. **B**: The toolkit tracks FLOPs while you fine-tune, so you can work out compliance with a single configuration flag and generate audit-ready documentation.
3. **B**: The committee relied on provenance evidence rather than AI detectors, which shows why detector output alone shouldn&#39;t decide anything.
4. **C**: AWS says the Quick agents can take an active role inside its new AI-native office tools.
5. **B**: ARTEX chains attack stages end to end, so defenders should assume agentic tooling can compress the time from reconnaissance to privilege escalation.
</details>
