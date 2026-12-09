# Agentic Dev Bulletin — Weekly · 2026-12-09

_Covers 2026-12-02 12:41 → 2026-12-09 21:15 UTC · continues from 2026-12-02 · 18 stories from 150 candidates · curated by Claude (claude-sonnet-5-5)_

## TL;DR
- OpenAI Agents SDK v1 alpha removes the default turn limit; set max_turns explicitly to avoid runaway costs. [1]
- Framework releases bring breaking changes: Microsoft checkpoint IDs and SGLang 1.0 strictness. [2][3]
- Open-weight models: Qwen4-35B-A3B and MiniMax M4 launched; vLLM 0.35 and Ollama support the new models. [6][7][5]
- Agent payments and governance arrive on AWS AgentCore. [8][9]
- Anthropic bans Claude use for cryptanalysis. [10]
## Trends every AI engineer should know
- **Human-approval and governance layers for agent actions** _(growing, continuing since 2026-12-02)_: AWS&#39;s AgentCore payments uses hosted buyer approval and signed mandates, and AgentCore Policy enforces guardrails at the gateway. Microsoft&#39;s framework treats agents as insider risks, and Formal raised funds to constrain agents at the network layer.
  **What to do:** Put approvals and policy enforcement outside the agent code. Evidence: [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/enable-safe-agentic-payments-through-your-agent-with-agentcore-payments/), [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore/), [Help Net Security (via Google News)](https://news.google.com/rss/articles/CBMiiwFBVV95cUxNRlVaUjRWU2x1aEQ3VmJtM016WWdGQlRRX2NFcjI4cElQeERuWFRfcDZ4SkVxT2dZRS1zNHdnX3BGUVBfOUxsQU1ESHVRRnU4dkZQRWd2MlpQQUJuNTk0a2pFWjNDcF9RWDZkMW42Z2E2X1d0RE93azdiOVVfd1NxaGpTcHNoUEJjTjkw?oc=5), [TechCrunch Startups](https://techcrunch.com/2026/12/08/a-crypto-wunderkind-raised-35m-from-a16z-thrive-to-solve-ais-fundamental-cybersecurity-problem/)
- **Durable state and persistence built into agent frameworks** _(growing, continuing since 2026-11-30)_: Mastra added sequence storage and conversation branching, and Microsoft&#39;s framework retains restrictions across persistence and replay. AWS&#39;s agentic OS uses append-only event-log sessions.
  **What to do:** Choose frameworks with durable, replayable state for long-running agents. Evidence: [GitHub releases · mastra-ai/mastra](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.88.0), [GitHub releases · microsoft/agent-framework](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0), [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/agentic-os-how-aws-quick-runs-and-coordinates-agents/), [SiliconANGLE (via Google News)](https://news.google.com/rss/articles/CBMiugFBVV95cUxQZzJiVjdKNG5CcXRQV2h5UEp2MDVMNG8ydVB1eW1YS1JwZEV1VEFrd3Q4emdKVXI5bWJydmpLN2psUHUxMGRjSmZxLXR4bzY5elVEZGgzWmZTZVpMREJPLW5ieFhjb2xoREtKd3hac0ZveE1uelV2UDRFMDlBOTIwbnhyY3Y3X2JRQzRGM1RpS003bGRpWWQ0V3doVjNpU2d5TUdJUkRHWWtkQkNudEpZN2prenkxQXhCaWc?oc=5)
- **AI gateways and MCP as the cost/control plane** _(growing, continuing since 2026-12-02)_: AgentCore Gateway unifies auth behind one MCP endpoint, Nasuni hosts permission-aware MCP servers, and an AWS tokenomics framework targets agent cost governance.
  **What to do:** Centralize credentials, permissions and spend at the gateway. Evidence: [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/unify-multi-service-authentication-for-ai-agents-with-agentcore-gateway/), [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/governed-ai-access-to-file-data-with-nasuni-and-amazon-bedrock-agentcore/), [Amazon Web Services (AWS) (via Google News)](https://news.google.com/rss/articles/CBMi3AFBVV95cUxNY29xODRUSm9ieWJjVnBlVFhlbjVYYlNUVWYtNjFLSkU2V1drWGRWQ3B2Y2pGZFVTdnZHVmZna3NmeVdqNlNSSUpkbVVtSjdrbVc2TUtiSDJqTjFoS1VZU2lCX2RXRElGTXdJd0dGWHA2UlNOd3BIeHJWZG5mZTgwSmYwdmNabXBRUExoT2JMRkZfZjRyUGxzSDBFeGRtRV9YNFg3UXRQMXJkeVZqeDJ4eVNPdTV0Q1ZoNmUwN1pxMExmZ1l2UFRCNGhkeHY0ZDZwRllHVWxVTGFFNW1r?oc=5)
- **Agentic frameworks weaponized for offense, and defenses responding** _(growing, continuing since 2026-11-30)_: Anthropic banned Claude use for cryptanalysis, and the UK AISI compared Kimi K3.1 Pro with Claude Mythos 5 on cyber ranges. SACR finds firms lag AI-driven attackers.
  **What to do:** Expect usage policies and safeguards to constrain security-related agent work. Evidence: [TechCrunch AI](https://techcrunch.com/2026/12/08/anthropic-bans-use-of-claude-to-research-vulnerabilities-in-widely-used-encryption/), [Hacker News](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges), [The Decoder](https://the-decoder.com/unclear-ownership-and-superficial-security-checks-leave-companies-weeks-behind-ai-driven-attackers-sacr-finds/)
- **US big tech ships open weights** _(growing, continuing since 2026-12-02)_: Google released MedGemma 2 as open weights and Qwen4-35B-A3B arrived as Apache 2.0; MiniMax M4 is also open-weight.
  **What to do:** Open options are viable for local and cheap agent subtasks. Evidence: [MarkTechPost](https://www.marktechpost.com/2026/12/04/google-medgemma-2-open-medical-model/), [MarkTechPost](https://www.marktechpost.com/2026/12/04/alibaba-qwen4-35b-a3b-open-weight-moe-1m-context/), [MarkTechPost](https://www.marktechpost.com/2026/12/03/minimax-m4-open-weight-2-74t-moe-model/)
## 1 · Language models & agentic platforms
- Qwen4 35B A3B is priced at $0.024/$0.144 per million tokens with a 1,048,576-token context.
- llama.cpp had 10 releases in the window and +1376 stars; Ollama has the most stars at 189,746.
- Microsoft Agent Framework has 257 stars but +139 in the window.
- AutoGen has had no releases in the window; latest is python-v0.7.5.

### API models — newest per provider ([OpenRouter](https://openrouter.ai/models))

| Model | Released | Context | $ in /1M | $ out /1M | Caps |
|---|---|---:|---:|---:|---|
| [Google: Nano Banana 3](https://openrouter.ai/google/gemini-nano-banana-3) 🆕 | 2026-12-08 | 128K | $1.50 | $7.50 | tools, vision, reasoning |
| [Qwen: Qwen4 35B A3B](https://openrouter.ai/qwen/qwen4-35b-a3b) 🆕 | 2026-12-04 | 1M | $0.024 | $0.14 | tools, vision, reasoning |
| [Z.ai: GLM 5.4](https://openrouter.ai/z-ai/glm-5.4) | 2026-12-02 | 1M | $1.40 | $4.40 | tools, vision, reasoning |
| [Amazon Ergo](https://openrouter.ai/amazon/ergo-1.0) | 2026-12-01 | 1M | $1.00 | $3.00 | tools, reasoning |
| [Mistral: Pixtral Large 2502](https://openrouter.ai/mistralai/pixtral-large-2502) | 2026-11-20 | 125K | $2.00 | $6.00 | vision |
| [Google: Gemini 4 Neon](https://openrouter.ai/google/gemini-4-neon) | 2026-11-18 | 1M | $3.00 | $15.00 | tools, vision, reasoning |
| [OpenAI: GPT-6.2 Astra Pro](https://openrouter.ai/openai/gpt-6.2-astra-pro) | 2026-11-17 | 1.05M | $8.00 | $40.00 | tools, vision, reasoning |
| [OpenAI: GPT-6.2 Astra](https://openrouter.ai/openai/gpt-6.2-astra) | 2026-11-17 | 1.05M | $8.00 | $40.00 | tools, vision, reasoning |
| [Qwen: Qwen4 Max](https://openrouter.ai/qwen/qwen4-max) | 2026-11-16 | 1M | $1.43 | $4.28 | tools, vision, reasoning |
| [Anthropic: Claude Fable 5.2](https://openrouter.ai/anthropic/claude-fable-5.2) | 2026-11-09 | 1M | $8.00 | $40.00 | tools, vision, reasoning |
| [Anthropic: Claude Mythos 5.2](https://openrouter.ai/anthropic/claude-mythos-5.2) 🆕 | 2026-11-09 | 1M | $8.00 | $40.00 | tools, vision, reasoning |
| [Z.ai: GLM 5.3 FlashX Legal](https://openrouter.ai/z-ai/glm-5.3-flashx-legal) | 2026-11-02 | 1M | $0.37 | $1.25 | tools, vision, reasoning |
| [MoonshotAI: Kimi K3.1 Pro](https://openrouter.ai/moonshotai/kimi-k3.1-pro) | 2026-10-23 | 1M | $0.25 | $8.10 | tools, vision, reasoning |
| [DeepSeek: DeepSeek V4.1 Flash 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017) | 2026-10-17 | 1M | $0.020 | $0.20 | tools, vision, reasoning |
| [NVIDIA: Nemotron 3.5 Super VL](https://openrouter.ai/nvidia/nemotron-3.5-super-vl) | 2026-10-15 | 1M | $0.15 | $0.47 | tools, vision, reasoning |
| [Mistral: Mistral Large 4](https://openrouter.ai/mistralai/mistral-large-4-0) | 2026-10-06 | 1M | $0.70 | $2.10 | tools, vision, reasoning |
| [Cohere: Command A+](https://openrouter.ai/cohere/command-a-plus) | 2026-09-22 | 192K | $0.30 | $1.50 | tools, vision, reasoning |
| [SpaceXSI: Grok 4.7](https://openrouter.ai/x-ai/grok-4.7) | 2026-09-21 | 500K | $2.00 | $6.00 | tools, vision, reasoning |
| [DeepSeek: DeepSeek V4.1 Flash](https://openrouter.ai/deepseek/deepseek-v4.1-flash) | 2026-09-10 | 1M | $0.12 | $0.48 | tools, vision, reasoning |
| [SpaceXSI: Grok 4.6](https://openrouter.ai/x-ai/grok-4.6) | 2026-08-12 | 500K | $2.00 | $6.00 | tools, vision, reasoning |
| [NVIDIA: Nemotron 3.5 Lightning](https://openrouter.ai/nvidia/nemotron-3.5-lightning) | 2026-08-11 | 1M | $0.060 | $0.16 | tools, reasoning |
| [MoonshotAI: Kimi K3](https://openrouter.ai/moonshotai/kimi-k3) | 2026-07-16 | 1M | $0.19 | $15.90 | tools, vision, reasoning |


### Trending open-weight models ([Hugging Face](https://huggingface.co/models?sort=trending))
- **SLMs:** [flung-8b](https://huggingface.co/black-forest-labs/flung-8b) (9.03B), [Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) (4.17B), [cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b) (7.73B), [Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2) (0.4B), [Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct) (8.03B)
- **LLMs:** [Ergo](https://huggingface.co/Amazon-FMR/Ergo) (1105.55B), [MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) (15.0B), [flint-v1.1](https://huggingface.co/RecursiveSI/flint-v1.1) (39.79B), [Ergo-Uncensored](https://huggingface.co/OpenUncensored/Ergo-Uncensored) (1105.55B), [EKA-1](https://huggingface.co/soketlabs/EKA-1) (26.3B)
- **VLMs:** [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (56.82B), [Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG) (3.34B), [Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) (56.82B), [medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it) (25.81B), [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) (26.39B)

### Agentic frameworks & inference stacks

| Project | Stars | Δ | Latest release | Released |
|---|---:|---:|---|---|
| [Ollama](https://github.com/ollama/ollama) | 189.7k | +873 | [v0.40.21](https://github.com/ollama/ollama/releases/tag/v0.40.21) | 5d ago |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | 138.4k | +1376 | [b13121](https://github.com/ggml-org/llama.cpp/releases/tag/b13121) | today |
| [vLLM](https://github.com/vllm-project/vllm) | 98.6k | +518 | [v0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) | 1d ago |
| [AutoGen](https://github.com/microsoft/autogen) | 62.0k | +17 | [python-v0.7.5](https://github.com/microsoft/autogen/releases/tag/python-v0.7.5) | 435d ago |
| [CrewAI](https://github.com/crewAIInc/crewAI) | 61.7k | +215 | [1.15.51](https://github.com/crewAIInc/crewAI/releases/tag/1.15.51) | today |
| [LlamaIndex](https://github.com/run-llama/llama_index) | 53.2k | +89 | [v0.14.26](https://github.com/run-llama/llama_index/releases/tag/v0.14.26) | 25d ago |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 46.0k | +322 | [1.3.0](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0) | today |
| [Agno](https://github.com/agno-agi/agno) | 43.4k | +80 | [v3.3.2](https://github.com/agno-agi/agno/releases/tag/v3.3.2) | today |
| [SGLang](https://github.com/sgl-project/sglang) | 39.6k | +322 | [v1.0.0](https://github.com/sgl-project/sglang/releases/tag/v1.0.0) | 4d ago |
| [DSPy](https://github.com/stanfordnlp/dspy) | 39.5k | +107 | [3.5.0](https://github.com/stanfordnlp/dspy/releases/tag/3.5.0) | 29d ago |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | 31.1k | +135 | [v0.27.0](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0) | today |
| [smolagents](https://github.com/huggingface/smolagents) | 30.7k | +110 | [v1.26.0](https://github.com/huggingface/smolagents/releases/tag/v1.26.0) | 194d ago |
| [Mastra](https://github.com/mastra-ai/mastra) | 30.1k | +139 | [@mastra/core@1.88.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.88.0) | today |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | 25.1k | +71 | [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) | 67d ago |
| [Google ADK](https://github.com/google/adk-python) | 22.6k | +118 | [v2.16.1](https://github.com/google/adk-python/releases/tag/v2.16.1) | today |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | 21.6k | +109 | [v2.80.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0) | today |
| [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) | 8.8k | +64 | [v0.2.190](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.190) | 5d ago |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | 257 | +139 | [python-1.27.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) | 1d ago |

## 2 · Top 18 stories

### 1. [OpenAI Agents SDK v1 alpha drops default turn limit](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6)
**▲ High impact** · `frameworks` · next step: _check breaking changes_ · _follow-up, first covered 2026-11-30_ · 09 Dec

Alpha.6 lets you choose a model provider per agent and sign in locally with ChatGPT. The default max_turns is now None, versus 10 in alpha.5.

**Why it matters to you:** Loops can run unbounded and raise costs, so pass max_turns=10 to keep the old limit.

Sources: [GitHub release v1.0.0-alpha.6](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) · [GitHub release v0.27.0](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0) · [GitHub release v1.0.0-alpha.5](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.5) · [GitHub release v1.0.0-alpha.4](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.4)

### 2. [Microsoft Agent Framework 1.27 rejects absolute checkpoint IDs](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0)
**▲ High impact** · `frameworks` · next step: _check breaking changes_ · 08 Dec

python-1.27.0 preserves MCP information-flow labels on tool results across retries, persistence and replay. It also rejects absolute, rooted and drive-prefixed FileCheckpointStorage IDs.

**Why it matters to you:** Update checkpoint IDs to relative form such as ./Round-A.

Sources: [GitHub release python-1.27.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) · [GitHub release dotnet-1.29.0](https://github.com/microsoft/agent-framework/releases/tag/dotnet-1.29.0)

### 3. [SGLang 1.0 rejects unsupported settings and removes deprecated options](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)
**▲ High impact** · `infra` · next step: _check breaking changes_ · 04 Dec

SGLang 1.0 rejects settings previously adjusted with warnings, removes options deprecated in 0.5, and requires separate keys for admin routes. Invalid requests get a 4xx.

**Why it matters to you:** Serving configs that relied on silent adjustment may fail at startup.

Sources: [GitHub release v1.0.0](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)

### 4. [Mastra 1.88 adds Knowledge Sequences and conversation branching](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.88.0)
**● Medium impact** · `frameworks` · next step: _try it_ · 09 Dec

Knowledge can store sequence pages with cursor reads and keyword plus semantic search. Agents access them via knowledge_read, knowledge_search and knowledge_sequence.

**Why it matters to you:** Gives agents log-style storage on Postgres/LibSQL without custom tables.

Sources: [GitHub release @mastra/core@1.88.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.88.0) · [GitHub release @mastra/core@1.87.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.87.0)

### 5. [vLLM v0.35.0 adds Kimi K3.1 Pro, Inkling 2 and more models](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)
**● Medium impact** · `infra` · next step: _upgrade_ · 08 Dec

The release has 1709 commits from 571 contributors. Kimi K3.1 Pro is servable on Blackwell and MI355X, with Tencent HY4 and Inkling 2 also supported.

**Why it matters to you:** Upgrade to self-host these new models.

Sources: [GitHub release v0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)

### 6. [Alibaba releases Qwen4-35B-A3B, Apache 2.0 MoE with 1M context](https://www.marktechpost.com/2026/12/04/alibaba-qwen4-35b-a3b-open-weight-moe-1m-context/)
**▲ High impact** · `open-models` · next step: _evaluate_ · 04 Dec

MarkTechPost reports a 3B-active MoE with native 1M context and text, image and video input. It beats Qwen3.8-27B on 8 benchmarks. Ollama added support.

**Why it matters to you:** A cheap, permissively licensed long-context model for local agents.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/12/04/alibaba-qwen4-35b-a3b-open-weight-moe-1m-context/)

### 7. [MiniMax M4: 2.74T open-weight MoE with 1M context](https://www.marktechpost.com/2026/12/03/minimax-m4-open-weight-2-74t-moe-model/)
**● Medium impact** · `open-models` · next step: _evaluate_ · 04 Dec

MarkTechPost reports 66B active parameters, SSD KV-cache offload and $0.80/$3.10 per 1M tokens. It leads open peers on 27 of 30 benchmarks.

**Why it matters to you:** A strong open-weight candidate to benchmark on your agent tasks.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/12/03/minimax-m4-open-weight-2-74t-moe-model/)

### 8. [AgentCore payments adds agentic checkout with Stripe, PayPal, Amazon Pay](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/)
**● Medium impact** · `platforms` · next step: _evaluate_ · 09 Dec

Shopping agents can complete purchases in chat with buyer approval of each charge. The AWS post describes signed mandates and observability.

**Why it matters to you:** Payments now come with an approval pattern, reducing custom work.

Sources: [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/)

### 9. [AgentCore Gateway unifies multi-service auth behind one MCP endpoint](https://aws.amazon.com/blogs/machine-learning/unify-multi-service-authentication-for-ai-agents-with-agentcore-gateway/)
**● Medium impact** · `protocols` · next step: _read_ · 07 Dec

It supports 3LO, 2LO and IAM outbound authentication so agent code handles no credentials.

**Why it matters to you:** Keeps secrets out of agent code and simplifies tool access.

Sources: [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/unify-multi-service-authentication-for-ai-agents-with-agentcore-gateway/)

### 10. [Anthropic bans Claude use to research breaking widely used encryption](https://techcrunch.com/2026/12/08/anthropic-bans-use-of-claude-to-research-vulnerabilities-in-widely-used-encryption/)
**● Medium impact** · `safety-policy` · next step: _read_ · 08 Dec

Anthropic&#39;s usage policy now prohibits using Claude for novel methods to break widely used cryptography. The Decoder says filters could also block number theory research.

**Why it matters to you:** Security and math agents built on Claude may hit refusals.

Sources: [TechCrunch AI](https://techcrunch.com/2026/12/08/anthropic-bans-use-of-claude-to-research-vulnerabilities-in-widely-used-encryption/) · [TechCrunch (via Google News)](https://news.google.com/rss/articles/CBMiuAFBVV95cUxQQnVLc3BkcDR2dFhseVlYcjlqdzhuS0FyWGhpWkVkQU9oNW44eWZ1czl4R3BGTlBvdjc4Q01Ga21FdDAwMERrdlFORGY4T0hBalo4bG5RSEJad3J0OW9KcTJiSTdVdmxZemJEdFhvdHlTUmF1bXpFQlQyVFA4WEw3QkducFBIcU9OQkFzLTN3WkpLOEliRTBQSHJJR0o2bm9XbDBQcGc1QkNHVTJhd2EwZTlsY1FYMFly?oc=5) · [The Hacker News (via Google News)](https://news.google.com/rss/articles/CBMifkFVX3lxTE9lbFhpNzFpRFFkYkVXcy0zbjlZX3BGTnZ1N2tncUs5bDduVjlIMmFjbFJoNG53ZmlFQ0dTY0Ffd0JzOGpaOGV6QktUV3pRa0JHOGpGRHM0Q3BUTGNOSDhqZnRueUFvcUJyQkpYTUx1U2FCTjl0cDBSVHA4ZHBIUQ?oc=5) · [Yahoo Finance (via Google News)](https://news.google.com/rss/articles/CBMiwwFBVV95cUxPa2hiWmVHWER4cXlRWUdVcmVlWjM2eGV4Z1ItLVZzU3lkYTV1RWdFUzF4NWNwWEtsX3ljRjdRcVFkN05WMzJ5NGNucFlGSlJWaktCbFUzdndSTl9ZNS05WENwS3lzZ3FuWkRjOHlGWHlJSnRRMWFaazk4WVR0ZElCcl9hdE5NaGFkT2pPMG9ySTIya0hHRVhOWDBzUHJIdk9OYzlRY2RLQnplM09CWEpaU0tWT1NsN2VvXzlDN1BvT3BTOW8?oc=5)

### 11. [Google ADK 2.16.1 reloads credentials on 401 and supports Gemini 4 Live](https://github.com/google/adk-python/releases/tag/v2.16.1)
**○ Low impact** · `frameworks` · next step: _upgrade_ · 09 Dec

Automatic reloads of mTLS certificates and service account tokens on 401 errors, plus out-of-the-box Gemini 4 and later Live model support.

**Why it matters to you:** Fewer auth failures in long-running tool-using agents.

Sources: [GitHub release v2.16.1](https://github.com/google/adk-python/releases/tag/v2.16.1) · [GitHub release v2.16.0](https://github.com/google/adk-python/releases/tag/v2.16.0)

### 12. [Meta releases Muse Ember 1.1, a small model for agent subtasks](https://www.marktechpost.com/2026/12/09/meta-muse-ember-1-1-release/)
**● Medium impact** · `models` · next step: _evaluate_ · 09 Dec

MarkTechPost reports it scores 41 on the Artificial Analysis Intelligence Index, costs $0.07 per million input tokens and drops the long-prompt surcharge.

**Why it matters to you:** A cheap option for routing simple subtasks.

Sources: [MarkTechPost](https://www.marktechpost.com/2026/12/09/meta-muse-ember-1-1-release/)

### 13. [Google&#39;s Gemini business agent can use Claude and OpenAI models](https://the-decoder.com/google-brings-rival-ai-models-into-its-gemini-business-agent-while-launching-minis-as-ai-teammates/)
**○ Low impact** · `platforms` · next step: _watch_ · 09 Dec

The Decoder reports Gemini agent rolling out worldwide to businesses with Anthropic and OpenAI models alongside Google&#39;s. Minis act as teammates with company email addresses.

**Why it matters to you:** Platforms are going multi-model.

Sources: [The Decoder](https://the-decoder.com/google-brings-rival-ai-models-into-its-gemini-business-agent-while-launching-minis-as-ai-teammates/)

### 14. [RL on AgentCore lifts biomedical database agents from 47.8% to 73.2%](https://aws.amazon.com/blogs/machine-learning/optimize-biomedical-database-agents-on-agentcore-with-reinforcement-learning/)
**● Medium impact** · `practice` · next step: _read_ · 07 Dec

AWS and Phylo trained two agents with the AgentCore RL Toolkit and exposed them as MCP tools. Delegation cut frontier-model token usage by 75%.

**Why it matters to you:** Delegating to small RL-tuned specialist agents can cut token costs.

Sources: [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/optimize-biomedical-database-agents-on-agentcore-with-reinforcement-learning/)

### 15. [Anthropic guide: check whether simple code works before building an agent](https://the-decoder.com/anthropic-tells-companies-to-check-whether-simple-code-will-do-before-building-an-ai-agent/)
**○ Low impact** · `practice` · next step: _read_ · 08 Dec

The Decoder says Anthropic&#39;s guide describes a five-phase production process; most effort goes to system access, security reviews and approvals.

**Why it matters to you:** Budget for access and approvals, not just prototyping.

Sources: [The Decoder](https://the-decoder.com/anthropic-tells-companies-to-check-whether-simple-code-will-do-before-building-an-ai-agent/)

### 16. [Enable SGLang prefix caching on SageMaker for open-weight LLMs](https://aws.amazon.com/blogs/machine-learning/how-to-use-prompt-caching-for-llms-on-amazon-sagemaker-ai/)
**○ Low impact** · `infra` · next step: _try it_ · 07 Dec

AWS shows how to turn on SGLang prefix caching and measures time-to-first-token, throughput and cost savings.

**Why it matters to you:** Prefix caching is engine-level and available for self-hosted models.

Sources: [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/how-to-use-prompt-caching-for-llms-on-amazon-sagemaker-ai/)

### 17. [Gemini API previews mid-conversation instruction and tool changes](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)
**○ Low impact** · `platforms` · next step: _watch_ · 03 Dec

Google announced a preview of changing instructions and tools mid-conversation in the Gemini API.

**Why it matters to you:** Could allow dynamic agent behavior without restarting sessions.

Sources: [Google AI Blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/) · [Hacker News discussion](https://news.ycombinator.com/item?id=50785466)

### 18. [Strands Box runs policy-governed sandboxes on AgentCore runtime](https://aws.amazon.com/blogs/machine-learning/deploy-ai-agents-with-layered-policy-governed-isolation-using-strands-box-on-amazon-bedrock-agentcore-runtime/)
**○ Low impact** · `infra` · next step: _try it_ · 08 Dec

Same sandbox locally and in production; agent never holds tool credentials. Deploy via the AgentCore CLI.

**Why it matters to you:** Dev/prod parity for sandboxing.

Sources: [AWS Machine Learning](https://aws.amazon.com/blogs/machine-learning/deploy-ai-agents-with-layered-policy-governed-isolation-using-strands-box-on-amazon-bedrock-agentcore-runtime/)
## Startup buzz
- **● Reported** · funding · Exa: TechCrunch reports Exa, a search engine for AI agents, raised $500M at a $7B valuation, a 3x bump in 7 months, after raising $750M in seven months. ([TechCrunch Startups](https://techcrunch.com/2026/12/09/ai-search-startup-exa-raises-500m-at-7b-valuation-a-3x-bump-in-7-months/))
- **● Reported** · acquisition · Zenity: SDxCentral reports F5 will acquire AI agent security startup Zenity for $700M. ([SDxCentral (via Google News)](https://news.google.com/rss/articles/CBMikgFBVV95cUxOZVZ6SGFxS214WlhrUEpkS1JRaGtZUDVnb3hqWDhfX19mUUdtRDRfQi1STDhBMFdfcGJVejhvZldiOXRxV3Fac2lGZXIwM29KT1E2RE0xNnNWYlJlT1VscU9MdnlFLW5FWEFfWmVveUdKb0liTXl1TTRpS0Q4YndrcHBNbjRxTVBOeWQxZGpSbS1RUQ?oc=5))
- **● Reported** · funding · Formal: TechCrunch reports Formal, founded by Mokhtar Bacha, raised $35M from a16z and Thrive to restrict what AI agents can do at the network layer. ([TechCrunch Startups](https://techcrunch.com/2026/12/08/a-crypto-wunderkind-raised-35m-from-a16z-thrive-to-solve-ais-fundamental-cybersecurity-problem/))
- **● Reported** · funding · Kernel: Ohio Tech News reports Kernel, an AI agent browser startup, raised $60M. ([Ohio Tech News (via Google News)](https://news.google.com/rss/articles/CBMipwFBVV95cUxQZ2ZiREZlRTZ1UEFleThPTG5PV3NGZjVCN056VkhOMk12RHZ2MnNzVXFJMTMwVmlaNGlGWVdIUE1GQ2cxWElnZjk2dnZwdTNLV0FndWJlNXZvX3c1eWg1dXRtMmZSeHVPQzd2dldXVlQ4U3JqcUc1amgyUmlzZy1nWTQ5LWRYcnEzMXNEM0pzeS16QVBubjRBeGs4ZDM1VEY0MkMxelNkQQ?oc=5))
- **● Reported** · acquisition · Brex: GeekWire reports Brex acquired Seattle AI startup Logic to build agents for finance teams. ([GeekWire (via Google News)](https://news.google.com/rss/articles/CBMipgFBVV95cUxNZ2M1NG4wVUE5bWpDVEQwVXR5X2FsLWFCQjVJakRQQ19OR2FWekJmQjRaLWZLcUl1QXFaMkZRTmV1NXVJZ0gybTR2SnVlWGdxVmFYUDNrak1qaDZBUHlseXRVLVBhdG5BR3VQczNPTFRjaVN3QmtHRXl1UG1NQTFEN194c2RFcVVFR2NIakwxaW5welg2b0xWbEhobGQtZHljWjcyY1pR?oc=5))
- **● Reported** · acquisition · Chainalysis: PaymentsJournal reports Chainalysis acquired AI startup Gen Labs to monitor agentic payments. ([PaymentsJournal (via Google News)](https://news.google.com/rss/articles/CBMiowFBVV95cUxPdWFGaXBZWGVFOXgxODB3MW9neTlPY3ZJNFgtd29MaE9uTFE3VlZqenFnZ1puZjRTSEwySWUzVVFEeDJXaGYtcGdod1VwaVZHNUV6U0pId3ZxMVVJVzhrX1hsN2hTQ1M1cGtieW5aN3J1em9jVlVaTThMTVE5X0ZRWHQxUWIzaGZZSGhtaVRzT2xGYlJhenRfV2V1REpYVFFlZGg00gGoAUFVX3lxTFAwUWxGZ05oOFdRaW9FX1dSamNkc05CejNIN3kyTG01NGVGLUF2Sm5GWURUbDNZZ3VoWV9CUkJsQlRpTEdNMkVBQVRlS181aXFiRVdmSE14Mkd1eVprX0xkT1NUYmo5UjZJUFU5SThPaWNTbzZOMmZZQ2Q1T2wzSkVfeXo5WlVta0dWQkZqTURKQlBhbEpsNzVob3JwM184RFRZVmNkeUF3YQ?oc=5))
- **● Reported** · funding · AgentPhone: TechCrunch reports YC-backed AgentPhone raised $4.5M to let AI agents sign up for their own phone numbers. ([TechCrunch AI](https://techcrunch.com/2026/12/09/agentphone-raises-4-5m-to-give-ai-agents-their-own-phone-numbers/))
- **● Reported** · funding · Concept: TechCrunch reports Concept raised $18M to teach AI agents to be better coworkers. ([TechCrunch AI](https://techcrunch.com/2026/12/08/concept-raises-18m-to-teach-ai-agents-how-to-be-good-coworkers/))

## Weekly quiz
1. What breaking change did Microsoft Agent Framework python-1.27.0 make to FileCheckpointStorage?
   - A) It requires absolute paths
   - B) It rejects absolute, rooted and drive-prefixed IDs, requiring relative IDs
   - C) It drops file storage entirely
   - D) It encrypts all checkpoints
2. What happens to unsupported settings when upgrading to SGLang 1.0?
   - A) They are silently ignored
   - B) They are adjusted with a warning
   - C) They fail at startup or return a 4xx
   - D) They are moved to a config file
3. What does AgentCore Gateway let agent code avoid, per the AWS post?
   - A) Using MCP
   - B) Handling per-service credentials
   - C) Writing tool descriptions
   - D) Running in a sandbox
4. According to the AWS SageMaker post, prompt caching is...
   - A) Only a managed API feature
   - B) A property of the inference engine, e.g. SGLang prefix caching
   - C) Only available for closed models
   - D) Only for vision models
5. What does Mastra&#39;s new knowledge_sequence tool let agents do?
   - A) Write sequence-page items to Knowledge storage
   - B) Branch git repositories
   - C) Train models
   - D) Replace memory entirely

<details><summary>Answers</summary>

1. **B**: Checkpoint IDs must now be relative, such as ./Round-A.
2. **C**: Settings previously tolerated with a warning in 0.5 are now rejected, so test configs before upgrading.
3. **B**: It unifies backend services behind one MCP endpoint with outbound auth strategies (3LO, 2LO, IAM).
4. **B**: You can enable prefix caching yourself for open-weight LLMs.
5. **A**: Agents can read/search sequence items and write them via knowledge_sequence, backed by Postgres, LibSQL or in-memory.
</details>
