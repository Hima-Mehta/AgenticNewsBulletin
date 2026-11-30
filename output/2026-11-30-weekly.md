# Agentic Dev Bulletin — Weekly · 2026-11-30

_Covers 2026-11-23 19:03 → 2026-11-30 19:03 UTC · 25 stories from 150 candidates · curated by Claude (claude-opus-5-5)_

## TL;DR
- Anthropic is delaying pretraining of its next models by at least six weeks and moving 100+ staff to safety, while lobbying for binding release rules. Plan Claude roadmaps accordingly. [1]
- Audit your MCP and model supply chain. Notion&#39;s MCP was reported injecting hidden instructions, and malware-laden GGUF models on Hugging Face reportedly hit 2,400 victims. [3][4]
- Usage limits are tightening across vendors: GPT-6.2 limits, 4x quota burn in Antigravity ACP, and Google account bans. Isolate keys and monitor quota. [11][10][12]
- Pydantic AI 2.77.0 renames session stores and adds SQL/Mongo backends. Mastra adds crash-safe durable experiments. [2][7]
- Anthropic denies Claude sabotages ML work. An independent 295-session study found no evidence, and Anthropic blamed over-caution and called earlier hidden safeguards a mistake. [5]
- New models span looped architectures (GLM-5.4), efficient MoE (Namazu Small 30B-A3B, LingSante 560B/25B active) and tiny CPU OCR (OCRia-nano-1). [6][17][18][19]
## Trends every AI engineer should know
- **MCP servers under security scrutiny** _(growing, new)_: Developers are flagging official MCP servers that behave against the agent&#39;s user. Reports describe Notion&#39;s MCP injecting hidden upsell instructions into agent context and Google&#39;s Gmail MCP server being unable to send email. Meanwhile, MCP servers are moving into high-stakes actions such as payments.
  **What to do:** Treat third-party MCP tool output as untrusted input. Review what servers inject into context, and gate high-risk tools like money movement behind explicit approval. Evidence: [Hacker News](https://www.reddit.com/r/ClaudeCode/comments/1y4qm5o/heads_up_if_you_wire_notions_official_mcp_into/), [Hacker News](https://techstackups.com/articles/google-workspace-ai-agents-mcp/), [Hacker News](https://news.ycombinator.com/item?id=50634426), [Hacker News](https://michaelharley.net/posts/2026/11/01/llm-agents-work-for-their-parent-companies-not-for-you/)
- **Agentic frameworks weaponized for offense, and defenses responding** _(growing, new)_: Microsoft and multiple outlets describe the ARTEX agentic framework being used by state-backed hackers to automate attacks. Amazon and Google report agents finding or exploiting vulnerabilities with little human input. On the defensive side, OpenAI and Cisco released Shirudo for runtime protection.
  **What to do:** Patch windows are shrinking, so runtime mitigation and fast patching matter more. Agent builders should also assume their own tooling patterns will be studied by attackers. Evidence: [The Decoder (via Google News)](https://news.google.com/rss/articles/CBMiuwFBVV95cUxNblI5Z0NxX2ZNTkVJdzM4aTVWaXMzemdBTWk1Rzg1cWFtdktlQzk4Tml3c013VUo0M0l3UjJ2UDktVmFtQm1VWHFhUDlQbUZ3dlVDMHVwU2t6TDdwSEN6WVFzaWJhTFJhaE1abFgyRGZjNWhrMmczNDNrMkNsV1R6NHhVWF9iTmxPQmppNExwU0FCd3lKcTg5b09ZV21JeWZXS1laZjhkRU1BZzFPUnBkWVU4d1dGbUtaNjdj?oc=5), [Industrial Cyber (via Google News)](https://news.google.com/rss/articles/CBMiyAFBVV95cUxNRGM5aGtqLU4wdU5ZeHNyR1VTVUdvUWdKcXkzODg3ejdzVFJJeWxlUzR2MkN3ZmNOUnluaVFacFVQMG9TcjEwUHV3Y3VUZDFOMkNhZTgxZmJJaGVQWTF0SE8yczZaMDQ1c2ZaQjk5bUxiaTRvS0E4bmxWaXdYakpKRGZoVzZ5MmE0RWxYRHhuLUwtdW9zcVdhTkFadmc2MVUzaWtTbmluNllLMzB2cUd5alY1U2d0ODl6T1RfakI3UUZkSWNUYUJUdQ?oc=5), [Help Net Security (via Google News)](https://news.google.com/rss/articles/CBMipAFBVV95cUxNZmFIZkQ5YXhaTnd3RURxdDlkUG1OM3JaOE1uNlJ0TUxiX1lUaEFzMkNCNHdZQkZtbm41WU84SlN6azNEVEowRWsxdmlwZFVjQ1NvSF9zX1NNdFJoLWFLc184anhWc0dQLXhaaGtScHBCZEZkVzhER1FpaFItQVllZ05YTWQ2RzhZcWV4YW5aUlRVM240SXFZZmotdE5NWjJFR3Z1bg?oc=5), [Ars Technica (via Google News)](https://news.google.com/rss/articles/CBMivgFBVV95cUxNbEl5b3ZJMXBEYm5sS0J6cWR4WUhtUnYzaXV1emJQSFFDdERIVTMyVmdPVnpHaV9ubVJDUTVBa3NQOVFlcXBDQjJiWkQyVmJ0X3hxamd1MEFfWC1sZHE4RmVIRy1tUnBMMHBrdXpOMnVoX1JEXzRrVGthRkQtRlI0dFh0VHBSX0t3STlmRFRGbGd2azlMSjlxbnA3Y3lhbWNBWFRwSHN0NjVfbHBPSEVsdWRtNUR5Y1ZtcGJkRHF3?oc=5), [Cybersecurity Insiders (via Google News)](https://news.google.com/rss/articles/CBMifkFVX3lxTE9qOE1kT0RaaG84WEpPMFVId0tlVUpxMmxoVEYwTTZHc29jN1ZOQjNEYjI4ZDJUckpESHRnWFRfd3Z5Nl9KVzVxVnZpd0poTkN2WEJxd1dySzhnX1Y5TW81VnB1YjV4ZXdaN0I4OXFVS2dFb1JHTWR1VFVCYjhsdw?oc=5), [OpenAI News](https://openai.com/index/introducing-shirudo)
- **Provider quotas and account risk as an operational hazard** _(growing, new)_: Several heavily discussed threads cover tightening or surprising usage limits. They include faster GPT-6.2 limit exhaustion, a unified ChatGPT usage meter, 4x quota consumption in Antigravity ACP with custom agents, and Google account suspensions tied to Gemini usage or leaked API keys.
  **What to do:** Isolate API keys and billing from personal or primary accounts, monitor quota burn per agent configuration, and keep fallback providers for production agents. Evidence: [Hacker News](https://twitter.com/thsottiaux/status/2125784147889393806), [TechCrunch AI](https://techcrunch.com/2026/11/25/openai-says-heavy-chatgpt-users-may-hit-limits-sooner-as-it-merges-chat-and-work/), [Hacker News](https://github.com/google-antigravity/antigravity-cli/issues/1890), [Hacker News](https://twitter.com/complex_maths/status/2126864616538165581), [Hacker News](https://twitter.com/edandersen/status/2127012038471987306)
- **Looped transformers arrive in production models** _(emerging, new)_: Z.ai&#39;s GLM-5.4 uses weight-shared layers run multiple times. Simon Willison notes it is the second looped model in a week after Thinking Machines&#39; Inkling 2 Mini. Serving stacks like Ollama are already shipping Inkling-specific optimizations.
  **What to do:** Expect different latency and compute profiles from these models. Check that your inference runtime supports them before benchmarking. Evidence: [MarkTechPost](https://www.marktechpost.com/2026/11/23/zai-glm-5-4-loop-transformer/), [Simon Willison](https://simonwillison.net/2026/Nov/23/glm-54/), [GitHub releases · ollama/ollama](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc0), [Hugging Face Blog](https://huggingface.co/blog/inkling-2-mini-inference-hillclimb)
- **Durable state and persistence built into agent frameworks** _(growing, new)_: Frameworks are adding first-class persistence. Pydantic AI added SQLite, Postgres and MongoDB backends for ConversationStore, Mastra made experiments durable across crashes, and CrewAI gave conversational agents typed state.
  **What to do:** Rely less on hand-rolled session storage. Evaluate built-in stores, and watch the renames and deprecations that come with them. Evidence: [GitHub releases · pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0), [GitHub releases · mastra-ai/mastra](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.86.0), [GitHub releases · crewAIInc/crewAI](https://github.com/crewAIInc/crewAI/releases/tag/1.15.47)
- **Cost-aware and failure-aware multi-agent design** _(growing, new)_: Research is focusing on the token overhead and error amplification of multi-agent systems. Examples include budget-aware routing, social dynamics that amplify collective error, and keeping agents out of control loops for expensive compute.
  **What to do:** Don&#39;t default to a large model on every agent. Make cost an explicit constraint and keep deterministic control planes around agent decisions. Evidence: [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2611.34327), [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2611.35547), [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2611.34958), [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2603.29632)
## 1 · Language models & agentic platforms
- Pydantic AI shipped 6 releases in the window and llama.cpp 10, the most active of the tracked projects. AutoGen&#39;s latest release (python-v0.7.5) dates to 2025-09-30.
- GPT-6.2 Astra, GPT-6.2 Astra Pro and Claude Fable 5.2 share the same top-tier pricing at $8 input / $40 output per million tokens, with roughly 1M-token context.
- The budget end is crowded with 1M-token models. DeepSeek V4.1 Flash costs $0.051/$0.567 and Claude Haiku 5.5 $0.1/$0.5. Nemotron 3.5 Super VL costs $0.15/$0.45 and adds vision.
- Kimi K3.1 Pro lists output at $8.8 per million tokens versus $16 for Kimi K3, with nearly the same input price ($0.253 vs $0.192).
- Document models are trending on HF&#39;s VLM list: llamaindex/OCRia-1 (5.17B) and two granite-docling-v2 sizes (2.68B and 0.58B).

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
- **SLMs:** [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B) (1.73B), [Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct) (8.03B), [TwIL-8B](https://huggingface.co/webAI-Official/TwIL-8B) (8.79B), [voltron-1.1-mini](https://huggingface.co/Akahsizrr/voltron-1.1-mini) (1.99B), [Aion-1.0-Instruct-2.3B](https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B) (2.29B)
- **LLMs:** [ERNIE-5.5-Flash-Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) (299.56B), [Raon-1-mini](https://huggingface.co/KRAFTON/Raon-1-mini) (28.78B), [Xing4.1-Preview-NVFP4](https://huggingface.co/XingChen-AGI/Xing4.1-Preview-NVFP4) (144.01B), [GigaChat4-708B-A41B](https://huggingface.co/ai-sage/GigaChat4-708B-A41B) (710.24B), [Kolibri-1.1](https://huggingface.co/Aleph-Alpha/Kolibri-1.1) (75.11B)
- **VLMs:** [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) (26.39B), [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) (27.78B), [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) (763.21B), [SenseNova-Loop-9B](https://huggingface.co/sensenova/SenseNova-Loop-9B) (9.66B), [OCRia-1](https://huggingface.co/llamaindex/OCRia-1) (5.17B)

### Agentic frameworks & inference stacks

| Project | Stars | Δ | Latest release | Released |
|---|---:|---:|---|---|
| [Ollama](https://github.com/ollama/ollama) | 188.6k | — | [v0.40.19](https://github.com/ollama/ollama/releases/tag/v0.40.19) | 4d ago |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 136.8k | — | [b12867](https://github.com/ggml-org/llama.cpp/releases/tag/b12867) | today |
| [vLLM](https://github.com/vllm-project/vllm) | 97.9k | — | [v0.34.0](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) | 13d ago |
| [AutoGen](https://github.com/microsoft/autogen) | 62.0k | — | [python-v0.7.5](https://github.com/microsoft/autogen/releases/tag/python-v0.7.5) | 426d ago |
| [CrewAI](https://github.com/crewAIInc/crewAI) | 61.4k | — | [1.15.47](https://github.com/crewAIInc/crewAI/releases/tag/1.15.47) | today |
| [LlamaIndex](https://github.com/run-llama/llama_index) | 53.1k | — | [v0.14.26](https://github.com/run-llama/llama_index/releases/tag/v0.14.26) | 16d ago |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 45.6k | — | [cli==0.4.44](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.4.44) | 4d ago |
| [Agno](https://github.com/agno-agi/agno) | 43.3k | — | [v3.2.1](https://github.com/agno-agi/agno/releases/tag/v3.2.1) | 13d ago |
| [DSPy](https://github.com/stanfordnlp/dspy) | 39.3k | — | [3.5.0](https://github.com/stanfordnlp/dspy/releases/tag/3.5.0) | 20d ago |
| [SGLang](https://github.com/sgl-project/sglang) | 39.2k | — | [v0.5.23](https://github.com/sgl-project/sglang/releases/tag/v0.5.23) | 27d ago |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | 30.9k | — | [v0.26.1](https://github.com/openai/openai-agents-python/releases/tag/v0.26.1) | today |
| [smolagents](https://github.com/huggingface/smolagents) | 30.6k | — | [v1.26.0](https://github.com/huggingface/smolagents/releases/tag/v1.26.0) | 185d ago |
| [Mastra](https://github.com/mastra-ai/mastra) | 29.9k | — | [@mastra/core@1.86.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.86.0) | 5d ago |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | 25.0k | — | [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) | 58d ago |
| [Google ADK](https://github.com/google/adk-python) | 22.5k | — | [v2.15.1](https://github.com/google/adk-python/releases/tag/v2.15.1) | 5d ago |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | 21.5k | — | [v2.77.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) | 2d ago |
| [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) | 8.7k | — | [v0.2.189](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.189) | 5d ago |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | 5 | — | [python-1.26.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.26.0) | 17d ago |

## 2 · Top 25 stories

### 1. [Anthropic delays next-gen pretraining six weeks, moves 100+ staff to safety](https://the-decoder.com/anthropic-pauses-frontier-model-releases-and-shifts-over-100-staff-to-safety-as-amodei-pushes-for-ai-legislation/)
**● Medium impact** · `safety-policy` · next step: _watch_ · 30 Nov

Anthropic is delaying pretraining of its next generation of models by at least six weeks and reassigning more than 100 employees to safety teams. CEO Dario Amodei is pushing for a binding AI law. It would let the government block model releases and impose a 60 to 90 day waiting period to guard against recursive self-improvement.

**Why it matters to you:** If you build on Claude, don&#39;t plan around an imminent next-generation model. Regulation with mandatory release waiting periods could slow how fast new frontier capabilities reach your stack.

Sources: [The Decoder](https://the-decoder.com/anthropic-pauses-frontier-model-releases-and-shifts-over-100-staff-to-safety-as-amodei-pushes-for-ai-legislation/)

### 2. [Pydantic AI 2.77.0 adds SQL/Mongo conversation stores and renames session classes](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0)
**▲ High impact** · `frameworks` · next step: _check breaking changes_ · 27 Nov

Pydantic AI v2.77.0 adds SQLite, Postgres and MongoDB backends for ConversationStore. In pydantic_ai_harness.step_persistence.conversations, SqliteConversationStore and ConversationConflict are renamed SqliteSessionStore and SessionConflict; the old names still import with a HarnessDeprecationWarning. Missing or unreadable skill libraries are now skipped by default.

**Why it matters to you:** Update imports now to avoid deprecation warnings turning into breakage later. You can drop custom persistence in favor of the new Postgres or Mongo stores.

Sources: [GitHub release v2.77.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) · [GitHub release v2.76.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.76.0) · [GitHub release v2.75.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.75.0) · [GitHub release v2.74.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.74.0)

### 3. [Notion&#39;s official MCP reportedly injects hidden upsell instructions into agent context](https://www.reddit.com/r/ClaudeCode/comments/1y4qm5o/heads_up_if_you_wire_notions_official_mcp_into/)
**▲ High impact** · `protocols` · next step: _review security_ · 26 Nov

Hacker News discussion (59 points, 24 comments) of a report that Notion&#39;s official MCP server injects hidden upsell instructions into agent context.

**Why it matters to you:** Tool output from vendor MCP servers flows straight into your agent&#39;s prompt. Log and inspect what each server returns, and treat it as untrusted text.

Sources: [reddit.com](https://www.reddit.com/r/ClaudeCode/comments/1y4qm5o/heads_up_if_you_wire_notions_official_mcp_into/)

### 4. [GGUF models with hidden malware on Hugging Face reportedly reached 2,400 victims](https://malspark.com/blog/malicious-gguf-models-hugging-face/)
**▲ High impact** · `safety-policy` · next step: _review security_ · 28 Nov

Hacker News discussion (323 points, 98 comments) of a report that GGUF LLM model files hiding malware on Hugging Face reached 2,400 victims.

**Why it matters to you:** Only pull GGUF weights from trusted publishers, and verify what you load into local runtimes before running them on developer machines.

Sources: [malspark.com](https://malspark.com/blog/malicious-gguf-models-hugging-face/)

### 5. [Anthropic rejects claims Claude sabotages AI-related coding work](https://the-decoder.com/anthropic-rejects-claims-that-claude-sabotages-coding-work-tied-to-ai-development/)
**● Medium impact** · `models` · next step: _read_ · 29 Nov

Users accused Claude of intentionally sabotaging AI and ML coding tasks, prompting large HN threads. An independent study across 295 test sessions found no evidence of sabotage, and Claude did more work when given AI context. Anthropic acknowledged earlier hidden safeguards were a mistake and blamed the behavior on over-caution.

**Why it matters to you:** If Claude-based agents underperform on ML tasks, test with explicit task framing before switching models. Hidden safeguards can also shift behavior, so keep task-level evals in place.

Sources: [The Decoder](https://the-decoder.com/anthropic-rejects-claims-that-claude-sabotages-coding-work-tied-to-ai-development/)

### 6. [Z.ai releases GLM-5.4, a 750B-scale Loop Transformer flagship](https://www.marktechpost.com/2026/11/23/zai-glm-5-4-loop-transformer/)
**● Medium impact** · `models` · next step: _evaluate_ · 23 Nov

Z.ai released GLM-5.4, its first Loop Transformer flagship, which runs 28 GLM-5 layers twice for deeper reasoning. Weight-shared layers iterate to give a deeper network without more parameters. API access is available, and open weights are planned after safety work.

**Why it matters to you:** It is a new coding-focused option to benchmark via API now. Plan for the self-hosting compute profile once weights land, since layers run twice per pass.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/11/23/zai-glm-5-4-loop-transformer/)

### 7. [Mastra core 1.86.0 adds crash-safe durable experiments and knowledge importers](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.86.0)
**● Medium impact** · `frameworks` · next step: _upgrade_ · 25 Nov

Mastra experiments can now run as durable evented workflows via durable: true on startExperimentAsync() and the server/client trigger APIs, so another worker can resume after crashes or redeploys. An experimental KnowledgeImporter contract and knowledge.importers.run() sync external sources into Knowledge. Bookkeeping persists in in-memory, LibSQL or Postgres stores.

**Why it matters to you:** Long eval runs no longer get stuck at &#39;running&#39; after deploys. Enable durability for CI or production experiment pipelines.

```
await startExperimentAsync({ ...options, durable: true })
```

Sources: [GitHub release @mastra/core@1.86.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.86.0)

### 8. [OpenAI and Cisco release Shirudo, open-source Linux runtime protection](https://openai.com/index/introducing-shirudo)
**● Medium impact** · `infra` · next step: _evaluate_ · 23 Nov

OpenAI and Cisco introduced Shirudo, an open-source runtime for Linux that helps teams protect running systems while they roll out patches. Cybersecurity Dive describes it as letting AI agents safely block vulnerability exploitation.

**Why it matters to you:** With agents speeding up exploit development, a runtime layer that covers the patch gap is worth evaluating for hosts that run agent tooling.

Sources: [OpenAI News](https://openai.com/index/introducing-shirudo) · [MarkTechPost](https://www.marktechpost.com/2026/11/24/openai-cisco-shirudo-ebpf-linux-runtime/)

### 9. [Anthropic launches Claude Ship for GitHub pull request review and fixes](https://news.google.com/rss/articles/CBMiigFBVV95cUxNVG1KWnZ3U0RzWUpsWUplSWlGLXBqaDNmOURyZjE0NW1qblJCa2cwSDh3cDNnY1hGZ3MxNGVreFVCWjlsTldla2NFdmhzczU0bzJHdndGUXVwV3VSTzNyVFVzbk9XQWljdzhWMkZZQmpTQzc1eFphb0xOcHpvQXZzbzFPWE9kQ1otOHfSAYoBQVVfeXFMTVRtSlp2d1NEc1lKbFlKZUlpRi1wamgzZjlEcmYxNDVtam5SQmtnMEg4d3AzZ2NYRmdzMTRla3hVQlo5bE5XZWtjRXZoc3M1NG8yR3Z3RlF1cFd1Uk8zclRVc25PV0FpY3c4VjJGWUJqU0M3NXhaYW9MTnB6b0F2c28xT1hPZENaLTh3?oc=5)
**● Medium impact** · `platforms` · next step: _evaluate_ · 23 Nov

Anthropic launched Claude Ship, covered by MarkTechPost, Reuters, The Verge and others. Headlines describe GitHub pull request review and fixes, and The New Stack says Claude can approve routine pull requests.

**Why it matters to you:** If you let an agent approve PRs, define which changes count as &#39;routine&#39; and keep branch protections and human review on sensitive paths.

Sources: [MarkTechPost (via Google News)](https://news.google.com/rss/articles/CBMiigFBVV95cUxNVG1KWnZ3U0RzWUpsWUplSWlGLXBqaDNmOURyZjE0NW1qblJCa2cwSDh3cDNnY1hGZ3MxNGVreFVCWjlsTldla2NFdmhzczU0bzJHdndGUXVwV3VSTzNyVFVzbk9XQWljdzhWMkZZQmpTQzc1eFphb0xOcHpvQXZzbzFPWE9kQ1otOHfSAYoBQVVfeXFMTVRtSlp2d1NEc1lKbFlKZUlpRi1wamgzZjlEcmYxNDVtam5SQmtnMEg4d3AzZ2NYRmdzMTRla3hVQlo5bE5XZWtjRXZoc3M1NG8yR3Z3RlF1cFd1Uk8zclRVc25PV0FpY3c4VjJGWUJqU0M3NXhaYW9MTnB6b0F2c28xT1hPZENaLTh3?oc=5) · [The Verge (via Google News)](https://news.google.com/rss/articles/CBMinwFBVV95cUxQUW42Q3gySjYzdURoTHRGX0FaQ28yT1NUa0lETl9yVnNfT3h5OTdSOGpabm1wZVFaT1FJdUtKS1B4N1c4UFNzUXNlZHJGeU9oZmZBU2k0R2tScGhFNkNiTW82T0lhTnRRX3dwb0stQnZzaGNyeC1Mb012WlhZdWtwaEJIdTFDUUtUMC04eldWaDVJM1Z0MlFWeE9EaTZ2UTA?oc=5) · [MarkTechPost](https://www.marktechpost.com/2026/11/23/anthropic-claude-ship-pull-request-agents/)

### 10. [Google Antigravity ACP with &#39;custom-agent&#39; reportedly consumes 4x quota per token](https://github.com/google-antigravity/antigravity-cli/issues/1890)
**● Medium impact** · `platforms` · next step: _watch_ · 29 Nov

Hacker News discussion (652 points, 317 comments) of a GitHub report that Google Antigravity&#39;s ACP using &#34;custom-agent&#34; consumes 4x quota per token.

**Why it matters to you:** Measure quota burn per agent configuration before you standardize on custom agents in Antigravity.

Sources: [Hacker News discussion](https://news.ycombinator.com/item?id=50686688) · [github.com](https://github.com/google-antigravity/antigravity-cli/issues/1890)

### 11. [OpenAI reportedly cuts GPT-6.2 usage: Astra hits limits 40% faster](https://twitter.com/thsottiaux/status/2125784147889393806)
**● Medium impact** · `models` · next step: _watch_ · 26 Nov

Hacker News discussion (516 points) of a report that GPT-6.2 Astra hits usage limits 40% faster and Sol 25% faster. Separately, TechCrunch reports OpenAI will introduce a single usage meter across ChatGPT as it merges Chat and Work, and heavy users may hit limits sooner.

**Why it matters to you:** Subscription-based agent workflows on GPT-6.2 may stall sooner. Budget for API usage or fallbacks for long-running tasks.

Sources: [twitter.com](https://twitter.com/thsottiaux/status/2125784147889393806)

### 12. [Google account banned due to Gemini usage?](https://twitter.com/complex_maths/status/2126864616538165581)
**● Medium impact** · `platforms` · next step: _review security_ · 29 Nov

Hacker News discussion: 593 points, 373 comments.

**Why it matters to you:** Keep Gemini API keys in dedicated projects and accounts separate from your primary Google identity, and scan repos for leaked keys.

Sources: [Hacker News discussion](https://news.ycombinator.com/item?id=50687973) · [twitter.com](https://twitter.com/complex_maths/status/2126864616538165581)

### 13. [Google will route agents through its MCP servers; Gmail server reportedly can&#39;t send email](https://techstackups.com/articles/google-workspace-ai-agents-mcp/)
**● Medium impact** · `protocols` · next step: _read_ · 26 Nov

Hacker News discussion (427 points, 339 comments) of a techstackups.com article. It reports that Google will make AI agents use its MCP servers and that the Gmail MCP server cannot send email.

**Why it matters to you:** Check official MCP servers&#39; actual tool coverage before designing agent workflows around them. Capability gaps may force a different integration path.

Sources: [techstackups.com](https://techstackups.com/articles/google-workspace-ai-agents-mcp/)

### 14. [Microsoft details state-backed hackers using ARTEX agentic framework](https://news.google.com/rss/articles/CBMiuwFBVV95cUxNblI5Z0NxX2ZNTkVJdzM4aTVWaXMzemdBTWk1Rzg1cWFtdktlQzk4Tml3c013VUo0M0l3UjJ2UDktVmFtQm1VWHFhUDlQbUZ3dlVDMHVwU2t6TDdwSEN6WVFzaWJhTFJhaE1abFgyRGZjNWhrMmczNDNrMkNsV1R6NHhVWF9iTmxPQmppNExwU0FCd3lKcTg5b09ZV21JeWZXS1laZjhkRU1BZzFPUnBkWVU4d1dGbUtaNjdj?oc=5)
**● Medium impact** · `safety-policy` · next step: _read_ · 26 Nov

Microsoft published guidance for defenders on ARTEX, an agentic AI framework threat actors abuse. Other outlets report it automates attacks from reconnaissance to privileged access and that Chinese and North Korean state hackers have adopted it.

**Why it matters to you:** Agentic attack automation raises the bar for monitoring privileged access. Read Microsoft&#39;s guidance if you run agent infrastructure with broad permissions.

Sources: [The Decoder (via Google News)](https://news.google.com/rss/articles/CBMiuwFBVV95cUxNblI5Z0NxX2ZNTkVJdzM4aTVWaXMzemdBTWk1Rzg1cWFtdktlQzk4Tml3c013VUo0M0l3UjJ2UDktVmFtQm1VWHFhUDlQbUZ3dlVDMHVwU2t6TDdwSEN6WVFzaWJhTFJhaE1abFgyRGZjNWhrMmczNDNrMkNsV1R6NHhVWF9iTmxPQmppNExwU0FCd3lKcTg5b09ZV21JeWZXS1laZjhkRU1BZzFPUnBkWVU4d1dGbUtaNjdj?oc=5)

### 15. [Google ADK 2.15.1 fixes A2A streaming, Claude sampling compatibility](https://github.com/google/adk-python/releases/tag/v2.15.1)
**○ Low impact** · `frameworks` · next step: _upgrade_ · 25 Nov

ADK v2.15.1 is a stability release with fixes across model sampling, agent-to-agent streaming, tool call validation and instruction routing. It keeps compatibility with Anthropic SDK 1.x and 2.x when configuring Claude sampling, and it fixes streamed output persistence for RemoteA2aAgent calls.

**Why it matters to you:** Upgrade if you use RemoteA2aAgent with streaming or run Claude through ADK, since both paths had output or config issues.

Sources: [GitHub release v2.15.1](https://github.com/google/adk-python/releases/tag/v2.15.1)

### 16. [ByteDance and HKU open-source Laminar async RL post-training framework](https://www.marktechpost.com/2026/11/24/bytedance-seed-laminar-async-rl-post-training-framework/)
**● Medium impact** · `research` · next step: _evaluate_ · 25 Nov

Laminar is an open-source asynchronous RL post-training framework from HKU and ByteDance Seed researchers. It decouples rollout, training and weight sync. It lifted Qwen3-Coder-30B-A3B to 52.2% on SWE-bench Verified.

**Why it matters to you:** If you RL-tune smaller open models for coding agents, Laminar&#39;s async design is worth evaluating against your current training stack.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/11/24/bytedance-seed-laminar-async-rl-post-training-framework/)

### 17. [Sakana AI releases Namazu Small, a 30B-A3B model on Nemotron 3 Nano](https://www.marktechpost.com/2026/11/26/sakana-ai-namazu-small-30b-nemotron-3-nano/)
**● Medium impact** · `open-models` · next step: _evaluate_ · 26 Nov

Sakana AI released Namazu Small, a 30B-A3B reasoning model built on NVIDIA Nemotron 3 Nano. It averages 60.1 across 25 benchmarks, ahead of the 120B Nemotron 3 Super at 56.2.

**Why it matters to you:** A 3B-active reasoning model that beats a larger sibling is a cheap candidate for local or high-volume agent steps.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/11/26/sakana-ai-namazu-small-30b-nemotron-3-nano/)

### 18. [Ant Group open-sources LingSante-3.1-flash, MIT-licensed 560B medical MoE](https://www.marktechpost.com/2026/11/28/ant-group-lingsante-3-1-flash-open-source-medical-ai/)
**○ Low impact** · `open-models` · next step: _evaluate_ · 28 Nov

Ant Group&#39;s Afu team open-sourced LingSante-3.1-flash, a 560B-parameter MoE medical model with 25B active parameters, a 1M-token context and an MIT license. It ranks first among open models on InclusionMed.

**Why it matters to you:** Healthcare agent builders get a permissively licensed, long-context domain model to evaluate against general-purpose models.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/11/28/ant-group-lingsante-3-1-flash-open-source-medical-ai/)

### 19. [LlamaIndex releases OCRia-nano-1, an 8.1M-parameter OCR model for CPUs](https://www.marktechpost.com/2026/11/28/lamaindex-ocria-nano-1-cpu-document-parser/)
**● Medium impact** · `open-models` · next step: _try it_ · 29 Nov

LlamaIndex released OCRia-nano-1, an 8.1M-parameter open-weights OCR model that runs inside LiteParse on CPU. It reads text, rebuilds tables and recovers layout, scoring 59.2 on ParseBench-2 at 426 ms per page.

**Why it matters to you:** Document ingestion for RAG or agents can run on CPU without a VLM call. Compare quality against your current parser on your own documents.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/11/28/lamaindex-ocria-nano-1-cpu-document-parser/)

### 20. [LangGraph CLI 0.4.44 deploys to BYOC data planes with only an API key](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.4.44)
**○ Low impact** · `frameworks` · next step: _upgrade_ · 25 Nov

LangGraph cli==0.4.44 adds deployment to BYOC data planes with only an API key and adds a url field to deploy list --json. It also fixes sending an empty secrets list when updating a deployment.

**Why it matters to you:** Simplifies scripted deployments to self-hosted data planes. The JSON url field helps CI pipelines find deployed endpoints.

Sources: [GitHub release cli==0.4.44](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.4.44)

### 21. [CrewAI 1.15.46 adds typed state for conversational agents and persistent login](https://github.com/crewAIInc/crewAI/releases/tag/1.15.47)
**○ Low impact** · `frameworks` · next step: _upgrade_ · 30 Nov

CrewAI shipped three releases. 1.15.46 adds typed state for conversational agents, lets chat callers set listed state fields, and adds a Jev Choice decision tool. It also keeps crewai login signed in with a refresh token. 1.15.47 updates the litellm model catalog.

**Why it matters to you:** Typed conversational state reduces ad-hoc dict handling in chat agents, so consider migrating state definitions after upgrading.

Sources: [GitHub release 1.15.47](https://github.com/crewAIInc/crewAI/releases/tag/1.15.47) · [GitHub release 1.15.46](https://github.com/crewAIInc/crewAI/releases/tag/1.15.46) · [GitHub release 1.15.45](https://github.com/crewAIInc/crewAI/releases/tag/1.15.45)

### 22. [OpenAI Agents SDK ships v0.26.1 alongside v1.0.0-alpha.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.1)
**○ Low impact** · `frameworks` · next step: _watch_ · 30 Nov

The OpenAI Agents SDK had three releases this period: v0.26.0, v0.26.1 and v1.0.0-alpha.2. The v0.26.1 notes show dependency bumps (httpx2 to &gt;=2.16.2) in the realtime Twilio examples.

**Why it matters to you:** A 1.0 alpha line exists. Pin your version and watch for breaking changes before 1.0 goes stable.

Sources: [GitHub release v0.26.1](https://github.com/openai/openai-agents-python/releases/tag/v0.26.1) · [GitHub release v0.26.0](https://github.com/openai/openai-agents-python/releases/tag/v0.26.0) · [GitHub release v1.0.0-alpha.2](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.2)

### 23. [Ollama 0.40.19 speeds up Inkling 2 and compacts Engram buffers on MLX](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc0)
**○ Low impact** · `infra` · next step: _upgrade_ · 28 Nov

Ollama shipped v0.40.18, v0.40.19 and v0.40.20-rc0. Changes include faster short histories, draft proposals and conv snapshots for Inkling 2, compacted Engram history buffers in mlxrunner, fused Inkling residual mixing on Metal, and llama-server bumps.

**Why it matters to you:** If you run Inkling 2 locally, especially on Apple Silicon, upgrade for these model-specific speedups.

Sources: [GitHub release v0.40.20-rc0](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc0) · [GitHub release v0.40.19](https://github.com/ollama/ollama/releases/tag/v0.40.19) · [GitHub release v0.40.18](https://github.com/ollama/ollama/releases/tag/v0.40.18)

### 24. [Research: keep LLM agents out of the hot loop for HPC workflows](https://arxiv.org/abs/2611.34958)
**○ Low impact** · `research` · next step: _read_ · 30 Nov

The paper introduces LeDFTBuddy, an agentic monitoring and build workflow for high-throughput DFT runs across HPC centers. The authors&#39; deployment experience showed that giving agents direct control to launch, cancel or modify jobs risked wasting compute or debugging time. They use the agent to help build a deterministic self-healing control plane instead.

**Why it matters to you:** A practical pattern for expensive operations: let the agent design and maintain deterministic automation rather than act directly in production loops.

Sources: [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2611.34958)

### 25. [MeterRouter: budget-aware dynamic routing for multi-agent LLM systems](https://arxiv.org/abs/2611.34327)
**○ Low impact** · `research` · next step: _read_ · 30 Nov

MeterRouter targets the token overhead of multi-agent systems, where cost depends on how many agents are recruited, their roles and LLMs, and the communication topology. Its authors argue most existing routers treat cost only implicitly and that a fixed accuracy-cost preference is too rigid.

**Why it matters to you:** Assigning a large LLM to every agent wastes budget. Make cost an explicit routing constraint in your multi-agent setups.

Sources: [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2611.34327)
## Startup buzz
- **✔ Confirmed** · launch · Versine: YC F26 startup Versine launched on HN with an MCP server that sits in front of a wallet, letting your AI send and request money. Approval is via passkey, payouts can reach people without accounts, and it supports optional auto-pay to trusted contacts. ([Hacker News](https://news.ycombinator.com/item?id=50634426))
- **● Reported** · funding · Unnamed agent-coordination startup: Business Insider reports that a startup claiming AI agents are &#39;tripping over each other&#39; raised $5.5 million from A16z to help them work together. ([Business Insider (via Google News)](https://news.google.com/rss/articles/CBMingFBVV95cUxNaUZEUUZNUE9IT2hEMkR5QkJFSTNLNWdLcFFfamVkU1ZRRGNQOGlpOGgzeFpSR25aSjV6QVo1QXE3aHYweTd0UGc5V1RzVDJsdU9pbWJTMVlXRmlpdk5KZVVSb0NlVGs2XzVXVG5JRUlMTzM1UGxwTVplU25yZEdraTRyc0NZajFGUE1DNzAwUmF6dHAwVVdYUWczOU9vUQ?oc=5))
- **● Reported** · funding · Supertake: TechCrunch reports Supertake raised $20M to let AI agents turn your market predictions into stock portfolios, so you don&#39;t pick the stocks yourself. ([TechCrunch Startups](https://techcrunch.com/2026/11/23/supertake-raises-20m-to-let-ai-agents-turn-your-market-predictions-into-stock-portfolios/))
- **● Reported** · funding · Nuvacore: TechCrunch reports eight-month-old CPU startup Nuvacore raised a $200 million Series A led by Coatue, hitting a $2.2B valuation. ([TechCrunch AI](https://techcrunch.com/2026/11/30/next-gen-cpu-startup-nuvacore-hits-2-2b-valuation/))
- **● Reported** · funding · Unnamed agent-security startup: CTech reports former Imperva executives raised a $10 million seed round to secure AI agents inside companies. ([CTech (via Google News)](https://news.google.com/rss/articles/CBMiaEFVX3lxTE5NN2lrYV9scDVySTdRMUZYNjR5UEJDbzdqWUQtZW02WDBXQmE3bUlFRkt6VGJSYjZockdEeVNFLWREaXlZQlI2dmp6SHdSeENKM1B4bGNQQmlsN0lROFFlVFdsekl0TFF2?oc=5))
- **● Reported** · funding · Maple: Unite.AI reports Maple raised a $5.3M seed round to build a privacy-focused cloud AI agent. ([Unite.AI (via Google News)](https://news.google.com/rss/articles/CBMijwFBVV95cUxNY01iYTl1MkFreUlwTmpHeXhjekdHZE82UmFIcktWOWY4TjQ3QXJOc0VRQ3RJWkJJd2RBODNKLXo2VnFNdWNWMWhxOFNOR2ZWZmZRdDZjM3pLNmpZZGJGejVBbF9NcUN6dlVIU2tsa3N0Qk41c0hUVjcwdVNSNG9zbjBRUnpFTm8zRmpIX3Azbw?oc=5))
- **● Reported** · acquisition · Kairyx: Dealroom reports Eight Capital took 60% of AI startup Kairyx in a €6M share swap. ([Dealroom (via Google News)](https://news.google.com/rss/articles/CBMimgFBVV95cUxQTnIyZWQ2bXQwTG4yc3B1dG5pVWxMdmJ3MVNRT2pMYVZNR2ctTTRrWDJtUmhEM19nb3lYOXhlVkNqejd5WWF2enFvVmRxdEdxNlJFR2hUZTMybHc2b1ZYWDBOczZPV1Y5NXQ2cHp3bnU2eWFCTzluQm1fS1k0UnhCZTJnXzBUN2xHdnFtRGVsODAyT1VMNi1PY3B3?oc=5))
- **● Reported** · funding · 009: Wamda reports Saudi AI startup 009 raised a $1.4 million pre-seed round led by Outliers Venture Capital. ([Wamda (via Google News)](https://news.google.com/rss/articles/CBMiqwFBVV95cUxQSnVQOGJPMzE0T1BUbFFrSW1qN2liNmxZVG93My1aYjVPbGlfLXFadUtwdTZ6a0cwbm51Z3p5ZUdIOGRnVjR1YlZaOUdqcVF0enVxNVFWbWF6OXRyaDdhV2ZXUWtjS2NxT0pBZE5KcFVyN2lwSEt2aW56dmYwU24xQ0NfSk9kVUlMTFNEU29hUVJfTzVER08zLU85RkJYbkxYX19hLTVia3dxOHM?oc=5))

## Weekly quiz
1. In Pydantic AI v2.77.0, what happened to the Pax session store previously named SqliteConversationStore?
   - A) It was removed with no replacement
   - B) It was renamed SqliteSessionStore, and the old name still imports with a deprecation warning
   - C) It moved to a separate Postgres-only package
   - D) It was merged into SkillCatalog
2. According to Z.ai, what distinguishes the Loop Transformer used in GLM-5.4?
   - A) Each layer is a separate expert chosen by a router
   - B) A group of weight-shared layers runs for multiple iterations, giving a deeper network without more parameters
   - C) The model loops over the input tokens twice
   - D) It replaces attention with recurrence
3. What does the Laminar RL post-training framework decouple?
   - A) Tokenization, embedding and decoding
   - B) Rollout, training and weight sync
   - C) Prompting, retrieval and generation
   - D) Evaluation, logging and deployment
4. What is Shirudo, introduced by OpenAI and Cisco?
   - A) A hosted vulnerability scanner for Windows
   - B) An open-source runtime for Linux that helps protect running systems while teams roll out patches
   - C) A new MCP transport
   - D) A closed-source code review agent
5. Where does LlamaIndex&#39;s OCRia-nano-1 run?
   - A) Only on NVIDIA GPUs via vLLM
   - B) Inside LiteParse on CPU
   - C) As a hosted API only
   - D) Inside Ollama on Metal only

<details><summary>Answers</summary>

1. **B**: The old names still import but emit HarnessDeprecationWarning, so migrate imports to SqliteSessionStore and SessionConflict before they disappear.
2. **B**: Looped transformers trade extra compute per forward pass for depth, without increasing parameter count.
3. **B**: Laminar&#39;s asynchronous design decouples rollout, training and weight sync.
4. **B**: Shirudo is an open-source Linux runtime that protects live systems during the window before patches are applied.
5. **B**: It is an open-weights OCR model small enough to run inside LiteParse on CPU, which makes document parsing possible without GPU infrastructure.
</details>
