# Agentic Dev Bulletin — Weekly · 2026-12-02

_Covers 2026-12-02 00:05 → 2026-12-02 18:40 UTC · continues from 2026-12-02 · 20 stories from 70 candidates · curated by Claude (claude-sonnet-5-5)_

## TL;DR
- OpenAI Agents SDK alpha.3 switches the default Agent/Runner to the Codex harness, moving the old Python workflows to openai_agents.classic. [1]
- Amazon open-sourced Ergo, a 1.1T MoE for agentic coding that runs on vLLM and SGLang, and AWS announced Claude on-premises. [2][6]
- CrewAI and Agno shipped releases with approval gates, MCP request signing and breaking authorization changes. [3][4]
- Research is converging on action-level authorization for delegated agents. [8][9]
- Always-on agents are reaching consumers via OpenAI Dots. [17]
## Trends every AI engineer should know
- **Durable state and persistence built into agent frameworks** _(growing, continuing since 2026-11-30)_: OpenAI Agents SDK alpha.3 lets Codex agents resume saved checkpoints on another worker and compact long conversations. CrewAI keeps tool calls across turns. Pydantic AI&#39;s notes touch on durable execution.
  **What to do:** Plan for checkpoints and resumable runs, and check that upgrades don&#39;t alter in-flight histories. Evidence: [GitHub releases · openai/openai-agents-python](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.3), [GitHub releases · crewAIInc/crewAI](https://github.com/crewAIInc/crewAI/releases/tag/1.15.48), [GitHub releases · pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0)
- **MCP servers under security scrutiny** _(growing, continuing since 2026-11-30)_: CrewAI now signs each MCP HTTP request and fixed a path traversal issue. A paper proposes execution-bound permits so an injected agent can&#39;t swap call parameters.
  **What to do:** Authenticate MCP calls and bind approvals to exact actions. Evidence: [GitHub releases · crewAIInc/crewAI](https://github.com/crewAIInc/crewAI/releases/tag/1.15.48), [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2612.00103)
- **Human-approval and governance layers for agent actions** _(growing, new)_: CrewAI adds approval pauses before tools run, and OCL checks proposed actions against hard constraints. Another paper covers bounded autonomy and verifiable safety.
  **What to do:** Add policy checks and approval gates between the model and side-effecting tools. Evidence: [GitHub releases · crewAIInc/crewAI](https://github.com/crewAIInc/crewAI/releases/tag/1.15.48), [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2606.04306), [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2610.08815)
- **US big tech ships open weights** _(growing, continuing since 2026-12-02)_: Amazon released the open-weight Ergo for agentic coding. Google DeepMind released CellGemma under Apache 2.0, and IBM released Granite Docling V2 under Apache 2.0.
  **What to do:** Self-hostable models from big vendors broaden choices for cost and privacy. Evidence: [MarkTechPost](https://www.marktechpost.com/2026/12/01/amazon-ergo-open-weight-coding-model/), [MarkTechPost](https://www.marktechpost.com/2026/12/01/google-deepmind-cellgemma-open-model-cell-response/), [MarkTechPost](https://www.marktechpost.com/2026/12/02/ibm-granite-docling-v2-doclang-document-conversion/)
- **Always-on consumer agents arrive** _(emerging, new)_: OpenAI is rolling out Dots in the EEA and to ChatGPT Plus, and Meta&#39;s Muse agent ships in a $299 device in the US.
  **What to do:** Proactive agents raise user expectations for background action and permissions. Evidence: [The Decoder](https://the-decoder.com/openai-gets-a-head-start-over-meta-and-anthropic-in-bringing-always-on-ai-assistants-to-european-consumers/), [TechCrunch AI](https://techcrunch.com/2026/12/02/openai-rolls-out-dots-agent-to-chatgpt-plus/), [The Decoder](https://the-decoder.com/meta-puts-its-muse-ai-agent-into-a-299-pocket-gadget-for-us-buyers-as-eu-users-wait-beyond-the-uk-rollout/)
## 1 · Language models & agentic platforms
- Amazon Ergo (2026-12-01) is listed at $1.0 input and $3.0 output per million tokens with a 1,048,576-token context.
- Z.ai GLM 5.4 (2026-12-02) is listed at $1.4 input and $4.4 output per million tokens with vision.
- llama.cpp had 10 releases in the window, the most of any tracked project; CrewAI, OpenAI Agents SDK, Pydantic AI and Agno had one each.
- The HF trending LLM list is led by Amazon-FMR/Ergo and OpenUncensored/Ergo-Uncensored at 1105.55 on the same metric.

### API models — newest per provider ([OpenRouter](https://openrouter.ai/models))

| Model | Released | Context | $ in /1M | $ out /1M | Caps |
|---|---|---:|---:|---:|---|
| [Z.ai: GLM 5.4](https://openrouter.ai/z-ai/glm-5.4) | 2026-12-02 | 1M | $1.40 | $4.40 | tools, vision, reasoning |
| [Amazon Ergo](https://openrouter.ai/amazon/ergo-1.0) | 2026-12-01 | 1M | $1.00 | $3.00 | tools, reasoning |
| [Mistral: Pixtral Large 2502](https://openrouter.ai/mistralai/pixtral-large-2502) | 2026-11-20 | 125K | $2.00 | $6.00 | vision |
| [Google: Gemini 4 Neon](https://openrouter.ai/google/gemini-4-neon) | 2026-11-18 | 1M | $3.00 | $15.00 | tools, vision, reasoning |
| [OpenAI: GPT-6.2 Astra Pro](https://openrouter.ai/openai/gpt-6.2-astra-pro) | 2026-11-17 | 1.05M | $8.00 | $40.00 | tools, vision, reasoning |
| [OpenAI: GPT-6.2 Astra](https://openrouter.ai/openai/gpt-6.2-astra) | 2026-11-17 | 1.05M | $8.00 | $40.00 | tools, vision, reasoning |
| [Qwen: Qwen4 Max](https://openrouter.ai/qwen/qwen4-max) | 2026-11-16 | 1M | $1.43 | $4.28 | tools, vision, reasoning |
| [Google: Gemini 4 Hydrogen](https://openrouter.ai/google/gemini-4-hydrogen) | 2026-11-12 | 1M | $1.50 | $7.50 | tools, vision, reasoning |
| [Anthropic: Claude Fable 5.2](https://openrouter.ai/anthropic/claude-fable-5.2) | 2026-11-09 | 1M | $8.00 | $40.00 | tools, vision, reasoning |
| [Z.ai: GLM 5.3 FlashX Legal](https://openrouter.ai/z-ai/glm-5.3-flashx-legal) | 2026-11-02 | 1M | $0.37 | $1.25 | tools, vision, reasoning |
| [MoonshotAI: Kimi K3.1 Pro](https://openrouter.ai/moonshotai/kimi-k3.1-pro) | 2026-10-23 | 1M | $0.25 | $8.80 | tools, vision, reasoning |
| [DeepSeek: DeepSeek V4.1 Flash 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017) | 2026-10-17 | 1M | $0.020 | $0.20 | tools, vision, reasoning |
| [NVIDIA: Nemotron 3.5 Super VL](https://openrouter.ai/nvidia/nemotron-3.5-super-vl) | 2026-10-15 | 1M | $0.15 | $0.47 | tools, vision, reasoning |
| [Anthropic: Claude Haiku 5.5](https://openrouter.ai/anthropic/claude-haiku-5.5) | 2026-10-07 | 1M | $0.10 | $0.50 | tools, vision, reasoning |
| [Mistral: Mistral Large 4](https://openrouter.ai/mistralai/mistral-large-4-0) | 2026-10-06 | 1M | $0.70 | $2.10 | tools, vision, reasoning |
| [Qwen: Qwen3.8 Max Prime](https://openrouter.ai/qwen/qwen3.8-max-prime) | 2026-09-23 | 1M | $4.00 | $12.00 | tools, vision, reasoning |
| [Cohere: Command A+](https://openrouter.ai/cohere/command-a-plus) | 2026-09-22 | 192K | $0.30 | $1.50 | tools, vision, reasoning |
| [SpaceXSI: Grok 4.7](https://openrouter.ai/x-ai/grok-4.7) | 2026-09-21 | 500K | $2.00 | $6.00 | tools, vision, reasoning |
| [DeepSeek: DeepSeek V4.1 Flash](https://openrouter.ai/deepseek/deepseek-v4.1-flash) | 2026-09-10 | 1M | $0.051 | $0.48 | tools, vision, reasoning |
| [SpaceXSI: Grok 4.6](https://openrouter.ai/x-ai/grok-4.6) | 2026-08-12 | 500K | $2.00 | $6.00 | tools, vision, reasoning |
| [NVIDIA: Nemotron 3.5 Lightning](https://openrouter.ai/nvidia/nemotron-3.5-lightning) | 2026-08-11 | 1M | $0.050 | $0.16 | tools, reasoning |
| [MoonshotAI: Kimi K3](https://openrouter.ai/moonshotai/kimi-k3) | 2026-07-16 | 1M | $0.19 | $16.00 | tools, vision, reasoning |
| [Amazon: Nova 2 Lite](https://openrouter.ai/amazon/nova-2-lite-v1) | 2025-12-02 | 1M | $0.30 | $2.50 | tools, vision, reasoning |


### Trending open-weight models ([Hugging Face](https://huggingface.co/models?sort=trending))
- **SLMs:** [cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b) (7.73B), [Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct) (8.03B), [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B) (1.73B), [voltron-1.1-mini](https://huggingface.co/Akahsizrr/voltron-1.1-mini) (1.99B), [I-Deleted-Linux-ZeroApp-2B](https://huggingface.co/alesha-pro/I-Deleted-Linux-ZeroApp-2B) (2.52B)
- **LLMs:** [Ergo](https://huggingface.co/Amazon-FMR/Ergo) (1105.55B), [GigaChat4-708B-A41B](https://huggingface.co/ai-sage/GigaChat4-708B-A41B) (710.24B), [InfiX-V1-base](https://huggingface.co/InfiX-ai/InfiX-V1-base) (210.62B), [GigaChat4-37B-A4B](https://huggingface.co/ai-sage/GigaChat4-37B-A4B) (38.26B), [Inkling-2-Mini-3D-Coder](https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder) (26.39B)
- **VLMs:** [Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG) (3.34B), [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) (26.39B), [granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b) (2.68B), [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) (27.78B), [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) (763.21B)

### Agentic frameworks & inference stacks

| Project | Stars | Δ | Latest release | Released |
|---|---:|---:|---|---|
| [Ollama](https://github.com/ollama/ollama) | 188.9k | +83 | [v0.40.19](https://github.com/ollama/ollama/releases/tag/v0.40.19) | 6d ago |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 137.0k | +60 | [b12929](https://github.com/ggml-org/llama.cpp/releases/tag/b12929) | today |
| [vLLM](https://github.com/vllm-project/vllm) | 98.0k | +50 | [v0.34.0](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) | 15d ago |
| [AutoGen](https://github.com/microsoft/autogen) | 62.0k | +1 | [python-v0.7.5](https://github.com/microsoft/autogen/releases/tag/python-v0.7.5) | 428d ago |
| [CrewAI](https://github.com/crewAIInc/crewAI) | 61.4k | +20 | [1.15.48](https://github.com/crewAIInc/crewAI/releases/tag/1.15.48) | today |
| [LlamaIndex](https://github.com/run-llama/llama_index) | 53.1k | +10 | [v0.14.26](https://github.com/run-llama/llama_index/releases/tag/v0.14.26) | 18d ago |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 45.7k | +42 | [1.2.25](https://github.com/langchain-ai/langgraph/releases/tag/1.2.25) | 1d ago |
| [Agno](https://github.com/agno-agi/agno) | 43.4k | +5 | [v3.3.0](https://github.com/agno-agi/agno/releases/tag/v3.3.0) | today |
| [DSPy](https://github.com/stanfordnlp/dspy) | 39.3k | +11 | [3.5.0](https://github.com/stanfordnlp/dspy/releases/tag/3.5.0) | 22d ago |
| [SGLang](https://github.com/sgl-project/sglang) | 39.3k | +24 | [v0.5.23](https://github.com/sgl-project/sglang/releases/tag/v0.5.23) | 29d ago |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | 31.0k | +10 | [v0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) | 1d ago |
| [smolagents](https://github.com/huggingface/smolagents) | 30.6k | +6 | [v1.26.0](https://github.com/huggingface/smolagents/releases/tag/v1.26.0) | 187d ago |
| [Mastra](https://github.com/mastra-ai/mastra) | 30.0k | +18 | [@mastra/core@1.86.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.86.0) | 7d ago |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | 25.0k | +2 | [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) | 60d ago |
| [Google ADK](https://github.com/google/adk-python) | 22.5k | +13 | [v2.15.1](https://github.com/google/adk-python/releases/tag/v2.15.1) | 7d ago |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | 21.5k | +15 | [v2.78.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0) | today |
| [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) | 8.7k | +6 | [v0.2.189](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.189) | 7d ago |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | 118 | +23 | [python-1.26.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.26.0) | 19d ago |

## 2 · Top 20 stories

### 1. [OpenAI Agents SDK v1.0.0-alpha.3 makes Codex harness the default](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.3)
**▲ High impact** · `frameworks` · next step: _check breaking changes_ · _follow-up, first covered 2026-11-30_ · 02 Dec

The release runs the same agent loop as the Codex CLI inside your Python process. `from openai_agents import Agent, Runner` now selects Codex. Existing workflows can use `openai_agents.classic`, and Codex agents can compact conversations and resume saved checkpoints on another worker.

**Why it matters to you:** Imports change behavior silently, so pin versions and move existing code to the classic namespace before trying Codex agents.

```
from openai_agents import Agent, Runner
```

Sources: [GitHub release v1.0.0-alpha.3](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.3)

### 2. [Amazon releases Ergo, a 1.1T open-weight MoE for agentic coding](https://www.marktechpost.com/2026/12/01/amazon-ergo-open-weight-coding-model/)
**▲ High impact** · `open-models` · next step: _evaluate_ · 02 Dec

Ergo has 55B active parameters and a 1M-token context. It scores 74.2% on DeepSWE and runs on Bedrock or self-hosted vLLM and SGLang.

**Why it matters to you:** A large open-weight coding model that you can self-host or call via Bedrock is worth benchmarking against your current coding agent model.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/12/01/amazon-ergo-open-weight-coding-model/)

### 3. [CrewAI 1.15.48 adds tool approvals, MCP request signing and fixes](https://github.com/crewAIInc/crewAI/releases/tag/1.15.48)
**▲ High impact** · `frameworks` · next step: _upgrade_ · 02 Dec

New features keep tool calls and results across conversational turns, and pause a turn for approval before listed tools run. Each MCP HTTP request can be signed with an httpx.Auth. Fixes include a path traversal issue, tool-call ID generation and a semver dependency vulnerability.

**Why it matters to you:** Approval gates and signed MCP requests give you built-in controls for risky tools; the security fixes make upgrading worthwhile.

Sources: [GitHub release 1.15.48](https://github.com/crewAIInc/crewAI/releases/tag/1.15.48)

### 4. [Agno v3.3.0 ships breaking Product-to-Goal rename and auth change](https://github.com/agno-agi/agno/releases/tag/v3.3.0)
**▲ High impact** · `frameworks` · next step: _check breaking changes_ · 02 Dec

/company/products moves to /company/goals, with goal_id and objective fields; old REST fields return 422. Token scopes now count alongside stored roles by default, and role-only deployments must set Authorization(trust_token_scopes=False).

**Why it matters to you:** Upgrading can break API clients and loosen your authorization if you rely on the role store alone, so audit both before deploying.

```
Authorization(trust_token_scopes=False)
```

Sources: [GitHub release v3.3.0](https://github.com/agno-agi/agno/releases/tag/v3.3.0)

### 5. [Pydantic AI v2.78.0 changes how for_run sees capability workspaces](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0)
**● Medium impact** · `frameworks` · next step: _check breaking changes_ · 02 Dec

A for_run now sees a workspace that a capability function supplies, where it used to see an unattached placeholder. Capability functions now run before other capabilities&#39; for_run when nothing else supplies the workspace. Under durable execution this can add steps to the history of an in-flight run.

**Why it matters to you:** If you use durable execution with workspace capabilities, test in-flight runs before upgrading.

Sources: [GitHub release v2.78.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0)

### 6. [AWS makes Anthropic Claude available on-premises via AI Factories](https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/)
**● Medium impact** · `platforms` · next step: _watch_ · 02 Dec

TechCrunch reports Claude becomes an option in AWS&#39;s fully managed AI Factories infrastructure. This puts Claude into customers&#39; data centers for the first time.

**Why it matters to you:** Data-residency-constrained teams may be able to run Claude-based agents on their own premises.

Sources: [TechCrunch AI](https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/)

### 7. [Qwen-Audio-3.1-Live is a full-duplex voice model that hands work to backends](https://www.marktechpost.com/2026/12/02/alibaba-qwen-audio-3-1-live-full-duplex-speech-model/)
**● Medium impact** · `models` · next step: _evaluate_ · 02 Dec

It is a hosted voice service that listens, speaks and hands work to a backend model at once. The launch post says it supports custom backend models and existing business agent systems.

**Why it matters to you:** It lets you put a voice front end on an existing agent backend without rewriting it.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/12/02/alibaba-qwen-audio-3-1-live-full-duplex-speech-model/)

### 8. [Execution-bound authorization proposed to stop agent call substitution](https://arxiv.org/abs/2612.00103)
**● Medium impact** · `safety-policy` · next step: _read_ · 02 Dec

The paper describes an attack where an injected agent keeps its credential but changes the recipient, resource or amount. EBDP has an external authorization service issue a single-use permit for the digest of one canonical call, and a gateway re-verifies it.

**Why it matters to you:** Valid credentials aren&#39;t enough: bind approvals to the exact call arguments at a gateway outside the agent.

Sources: [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2612.00103)

### 9. [Organizational Control Layer checks LLM agent actions against rules](https://arxiv.org/abs/2606.04306)
**○ Low impact** · `research` · next step: _read_ · 02 Dec

OCL checks proposed actions against hard constraints and learned rules before they take effect and can revise a rejected action. It proposes new rules from observed failures, adding them only after testing and curation. Learned rules cannot relax hard constraints.

**Why it matters to you:** It is a pattern for a pre-execution policy layer that improves from failures without weakening hard limits.

Sources: [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2606.04306)

### 10. [Audit finds coding-agent leaderboards can&#39;t show harness-specific advantages](https://arxiv.org/abs/2612.00693)
**● Medium impact** · `research` · next step: _read_ · 02 Dec

The paper audits Terminal-Bench 2.0 and SWE-bench Verified. Public records can&#39;t certify whether a harness helps one model more than another for any top-20 entry. None of the complete comparison squares has four submissions within 30 days with matching harness versions.

**Why it matters to you:** Don&#39;t pick a harness or model from leaderboard gaps alone; rerun controlled comparisons.

Sources: [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2612.00693)

### 11. [Study finds frontier models under-inform teammates in collaborative tasks](https://arxiv.org/abs/2612.01514)
**● Medium impact** · `research` · next step: _read_ · 02 Dec

Seven frontier models were paired across four collaborative engineering tasks with private constraints (702 live episodes). The study isolates under-informing even on runs that score a perfect 1.00. Standard task scores stay near 100%.

**Why it matters to you:** Multi-agent systems may pass task metrics while communication fails, so measure information sharing and handoffs.

Sources: [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2612.01514)

### 12. [IBM releases Granite Docling V2 open 2B and 500M document models](https://www.marktechpost.com/2026/12/02/ibm-granite-docling-v2-doclang-document-conversion/)
**● Medium impact** · `open-models` · next step: _try it_ · 02 Dec

Two Apache 2.0 vision-language models convert page images into structured DocLang in one pass. The 2B scores 95.8 across 20,502 pages, and the 500M runs 18.5 pages/s on 1 H100.

**Why it matters to you:** Small open document parsers can feed RAG and agent pipelines cheaply and on your own hardware.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/12/02/ibm-granite-docling-v2-doclang-document-conversion/)

### 13. [Audit shows document readers can return context-fitting numbers over printed ones](https://arxiv.org/abs/2612.00531)
**○ Low impact** · `research` · next step: _read_ · 02 Dec

Controlled audits hold target pixels fixed while changing surrounding amounts. A reader can return the number that fits nearby arithmetic rather than the one printed. A downstream checker may accept the coherent extraction.

**Why it matters to you:** Extraction pipelines in finance need checks beyond internal consistency.

Sources: [arXiv cs.MA (multi-agent)](https://arxiv.org/abs/2612.00531)

### 14. [Google DeepMind releases CellGemma, Apache 2.0 cell drug-response model](https://www.marktechpost.com/2026/12/01/google-deepmind-cellgemma-open-model-cell-response/)
**○ Low impact** · `open-models` · next step: _watch_ · 02 Dec

CellGemma is built on Gemma 4 E4B and predicts how human cells respond to drugs, cytokines and CRISPR edits. It beats a mean-shift baseline on all 32 held-out splits.

**Why it matters to you:** It shows Gemma 4 small models being adapted into permissively licensed domain specialists.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/12/01/google-deepmind-cellgemma-open-model-cell-response/)

### 15. [Prior Labs releases TabPFN-4 tabular model with 10M-row context](https://www.marktechpost.com/2026/12/02/prior-labs-tabpfn-4-tabular-foundation-model-10-million-rows/)
**○ Low impact** · `models` · next step: _watch_ · 02 Dec

TabPFN-4 uses up to 10 million rows as context in a single forward pass. It is available via the Prior Labs API, with open weights planned for 2027.

**Why it matters to you:** Agents handling tabular data could call it as a tool instead of training models.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/12/02/prior-labs-tabpfn-4-tabular-foundation-model-10-million-rows/)

### 16. [MolmoWeb 2 announced for open visual web agents with reinforcement learning](https://huggingface.co/blog/allenai/molmoweb2)
**○ Low impact** · `research` · next step: _read_ · 02 Dec

A Hugging Face Blog post introduces MolmoWeb 2, described as advancing open visual web agents with reinforcement learning. The candidate text is empty, so no further details are available.

**Why it matters to you:** If you build browser agents, an open visual web agent is worth checking as an alternative to closed ones.

Sources: [Hugging Face Blog](https://huggingface.co/blog/allenai/molmoweb2)

### 17. [OpenAI brings Dots agents to the EEA ahead of Meta and Anthropic](https://the-decoder.com/openai-gets-a-head-start-over-meta-and-anthropic-in-bringing-always-on-ai-assistants-to-european-consumers/)
**○ Low impact** · `industry` · next step: _watch_ · 02 Dec

The Decoder reports OpenAI is making its Dots agents available to consumers in the EEA before Meta Muse and Claude Duet. The assistants monitor connected services and reach out when action is needed. ChatGPT Wallet remains US-only.

**Why it matters to you:** Proactive, always-on assistants are becoming a consumer baseline, and your agent products will be compared to them.

Sources: [The Decoder](https://the-decoder.com/openai-gets-a-head-start-over-meta-and-anthropic-in-bringing-always-on-ai-assistants-to-european-consumers/)

### 18. [AWS unveils Trainium3SR inference system while adding Nvidia GPUs](https://the-decoder.com/amazon-is-building-its-own-faster-ai-chips-while-still-planning-to-add-two-million-nvidia-processors-by-late-2028/)
**○ Low impact** · `infra` · next step: _watch_ · 02 Dec

The Decoder reports AWS announced the Trainium3SR system at re:Invent 2026 and plans for 2 million more Nvidia GPUs by the end of 2028. With an added SRAM chip, Ergo is expected to reach up to 2,200 tokens per second.

**Why it matters to you:** Faster inference for Ergo could change latency budgets for agentic coding loops.

Sources: [The Decoder](https://the-decoder.com/amazon-is-building-its-own-faster-ai-chips-while-still-planning-to-add-two-million-nvidia-processors-by-late-2028/)

### 19. [MarkTechPost ranks 10 AI gateways including Bifrost, Portkey and LiteLLM](https://www.marktechpost.com/2026/12/01/10-best-ai-gateways/)
**○ Low impact** · `infra` · next step: _read_ · 02 Dec

The ranking compares gateways on latency, pricing, licensing, governance and deployment. It covers Bifrost, Portkey, LiteLLM, Kong, TrueFoundry, Cloudflare, Vercel, OpenRouter and Orq.ai.

**Why it matters to you:** A gateway is a place to centralize cost and access control, but treat a ranked listicle as a starting list only.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/12/01/10-best-ai-gateways/)

### 20. [CISA and FBI release guidance as federal agencies face AI-assisted attacks](https://news.google.com/rss/articles/CBMiqwFBVV95cUxOVDRTUlhGTmNZdHEySlF6VFhDbmdINnpKUnIwdmdkcW1zNG9CMjR3ZkFnUG1IOFk5QTJJcEpiSmZVZnBDaGdPY01KMldOa0lvMndRQmpaMXkyMjhBTDAwOUFjNEFwOGpCQmZTZkJEbURpYnNKX3dCVkZtaTRTR2J1elRldlFPdGpDeGgxd3g5LWZhLUlVMkdhNXRIN1JFQUlzdG11VllBUEpla0U?oc=5)
**○ Low impact** · `safety-policy` · next step: _read_ · 02 Dec

SecurityWeek reports federal agencies were targeted in AI-assisted attacks. CISA and the FBI released guidance in response. The candidate text gives only the headline.

**Why it matters to you:** Check the guidance when hardening agents and their credentials against AI-assisted attackers.

Sources: [SecurityWeek (via Google News)](https://news.google.com/rss/articles/CBMiqwFBVV95cUxOVDRTUlhGTmNZdHEySlF6VFhDbmdINnpKUnIwdmdkcW1zNG9CMjR3ZkFnUG1IOFk5QTJJcEpiSmZVZnBDaGdPY01KMldOa0lvMndRQmpaMXkyMjhBTDAwOUFjNEFwOGpCQmZTZkJEbURpYnNKX3dCVkZtaTRTR2J1elRldlFPdGpDeGgxd3g5LWZhLUlVMkdhNXRIN1JFQUlzdG11VllBUEpla0U?oc=5)
## Startup buzz
- **● Reported** · funding · Ora: TechCrunch reports Ora, valued at $435M six months after its founding, has a $75M raise backed by Sequoia, Index and Bessemer. It is working with Google, Anthropic and OpenAI on AI agent research. ([TechCrunch AI](https://techcrunch.com/2026/12/02/sequoia-index-and-bessemer-back-oras-75m-bet-to-make-the-web-ready-for-ai-agents/))
- **● Reported** · funding · Jeff Dean&#39;s AI startup: The FT, via Yahoo Finance Singapore, reports that former Google chief scientist Jeff Dean has raised $1.2 billion for an AI startup. ([Yahoo Finance Singapore (via Google News)](https://news.google.com/rss/articles/CBMiiwFBVV95cUxPejMtcmZCclZjc1F6YkhPUDRzaFNXT1F1WENkMXRmLThrVFlibzYxNFF0MFhEZ1kyUVRoUHBucmtTZzNCeDZkVEEwdGFubGRKS3R4ZG1fRXZYdjloZjJxZUlLQnAwc2U0bW1hZ1JQdFp2RXZ6MmxUUXBsMUlIQVVnd0FiQTVEUDdILW1z?oc=5))
- **● Reported** · acquisition · Stripe / ArchAstro: The Paypers reports Stripe has acquired AI coding agent startup ArchAstro. ([The Paypers (via Google News)](https://news.google.com/rss/articles/CBMiswFBVV95cUxQYnJYZWRqcXNaMHUwRDFkSTJxUkJpN1BTUzNuOHNtNnBSUC0tSHhBTWZiVW5XMVFFcUVGQUlXN2dzRGcxVTJELTdSaFR4THBWbDRhdlFSRDRESHE1V3ZLODJVLVl6c09lZDE0SHg4dGRRN0VKUDJCOURIemVOSVBCN1dyUUFnUHVDTXJzTWZoemo1MmUtbDhieHR6U3dWS21SbUpLMmpZajY5Z3ZsVVAya3QtTQ?oc=5))
- **● Reported** · partnership · Jio / Accenture: TechCrunch reports Jio and Accenture are forming a $480M venture to build and sell enterprise AI products in the US. It will use Reliance&#39;s businesses to develop and test the products and Accenture&#39;s customer base to sell them. ([TechCrunch AI](https://techcrunch.com/2026/12/02/ambanis-jio-takes-aim-at-the-u-s-enterprise-ai-market-in-480m-venture-with-accenture/))
- **● Reported** · people · New UK AI lab: Sifted reports that ex-DeepMind and Meta scientists are joining a Turing Institute veteran&#39;s new AI lab. ([Sifted](https://sifted.eu/articles/devotion-labs-founding-team/))
- **● Reported** · launch · OpenAI: TechCrunch reports OpenAI is rolling out its Dots agent to ChatGPT Plus, along with a mobile app redesign that adds a tab for Dots. ([TechCrunch AI](https://techcrunch.com/2026/12/02/openai-rolls-out-dots-agent-to-chatgpt-plus/))

## Weekly quiz
1. What does CrewAI 1.15.48 let you do before listed tools run in a conversation turn?
   - A) Pause the turn for approval
   - B) Automatically retry the tool
   - C) Cache the tool output
   - D) Route the call to another model
2. In Agno v3.3.0, what must you set if the role store alone should decide authorization?
   - A) Authorization(trust_token_scopes=False)
   - B) Authorization(strict_roles=True)
   - C) Disable stored roles
   - D) Rename Product to Goal
3. What does `from openai_agents import Agent, Runner` select in OpenAI Agents SDK v1.0.0-alpha.3?
   - A) The Codex harness
   - B) The classic Python loop
   - C) The realtime engine
   - D) A remote-hosted runtime
4. How can Amazon&#39;s Ergo model be run according to the report?
   - A) Bedrock or self-hosted vLLM and SGLang
   - B) Only on Bedrock
   - C) Only through a hosted API from Hugging Face
   - D) Only on Trainium
5. In the EBDP paper, what does the authorization service issue to stop an injected agent from changing the recipient or amount?
   - A) A single-use permit for the digest of one canonical call
   - B) A longer-lived API key
   - C) A broader role grant
   - D) A signed model prompt
6. What does Qwen-Audio-3.1-Live do alongside listening and speaking?
   - A) Hands work to a backend model
   - B) Fine-tunes itself on calls
   - C) Runs only on-device
   - D) Replaces the agent framework

<details><summary>Answers</summary>

1. **A**: Approval gates for chosen tools give a human-in-the-loop checkpoint before risky actions.
2. **A**: Token scopes now count alongside stored roles by default, so role-only deployments must opt out.
3. **A**: The classic implementation moved to openai_agents.classic, so existing code may need import changes.
4. **A**: Open weights allow self-hosting on common inference servers as well as managed use.
5. **A**: Binding approval to the exact call defeats substitution even when the agent&#39;s credential is valid.
6. **A**: It acts as a voice front end that can sit on top of existing backend models and agent systems.
</details>
