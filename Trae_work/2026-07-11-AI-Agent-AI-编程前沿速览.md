---
title: 2026-07-11 AI Agent 与 AI 编程前沿速览
date: 2026-07-12
tags:
  - AI
  - AI-Agent
  - AI-编程
  - OpenAI
  - GitHub-Copilot
  - Gemini
  - Anthropic
aliases:
  - 2026-07-11 AI 日报
  - AI Agent 与 AI 编程前沿速览
---

# 2026-07-11 AI Agent 与 AI 编程前沿速览

## 说明

按 `2026-07-11` 这一天严格核查后，高等级的一手公开新增并不算密集。最有分量、且与 `AI Agent`、`AI 编程` 最相关的更新，主要集中在 `7 月 9 日到 7 月 10 日`，并在 `7 月 11 日` 持续扩散、上线与被开发者吸收。因此，下文采用“两层口径”整理：

1. 严格说明：`7 月 11 日当天` 本身缺少足够多的头部公司新公告或重量级并购披露。
2. 实用补充：纳入 `7 月 7 日到 7 月 10 日` 仍处于新鲜窗口、且对 `7 月 11 日` 判断最有影响的关键更新。

## 按主题分类摘要

### 模型与产品发布

| 主题 | 关键事实 | 影响 |
|---|---|---|
| OpenAI 将 `GPT-5.6 Sol` 推入 ChatGPT | OpenAI 已开始把 `GPT-5.6 Sol` 推向符合条件的付费 ChatGPT 方案；在标准 ChatGPT 会话中，`Medium`、`High`、`Extra High` 推理由 `GPT-5.6 Sol` 驱动，`Pro` 由 `GPT-5.6 Sol Pro` 驱动；`Work`、`Codex`、`API` 则可使用更完整的 `Sol / Terra / Luna` 组合。[OpenAI Help Center：GPT-5.6 in ChatGPT](https://help.openai.com/ja-jp/articles/20001354-gpt-56-in-chatgpt) [OpenAI Help Center：A preview of GPT-5.6 Sol, Terra, and Luna](https://help.openai.com/en/articles/20001325-a-preview-of-gpt-56-sol-terra-and-luna) | 这是近期最值得关注的一条，因为它不只是“新模型上线”，而是把前沿推理能力直接接到日常对话、长任务工作流和编程入口上。 |
| GitHub Copilot 接入 `GPT-5.6` 三型号 | GitHub 于 `7 月 9 日` 宣布，`GPT-5.6 Sol / Terra / Luna` 已开始在 GitHub Copilot 中逐步上线，覆盖 `VS Code`、`Visual Studio`、`CLI`、`cloud agent`、`GitHub Copilot app`、`JetBrains`、`Xcode`、`Eclipse` 等多入口。[GitHub Changelog](https://github.blog/changelog/2026-07-09-openais-gpt-5-6-sol-terra-and-luna-are-now-available-in-github-copilot/) | 新模型不再停留在实验室或 API，而是被快速分发到主流编程界面，说明模型升级已开始直接改变开发者的默认工作台。 |

### Agent 基础设施

| 主题 | 关键事实 | 影响 |
|---|---|---|
| Gemini API 的 Managed Agents 补齐生产能力 | Google 于 `7 月 7 日` 为 Gemini API 的托管 Agent 增加 `background execution`、`remote MCP server integration`、`custom function calling`、`credential refresh` 等能力；Google 明确把它定位成“可靠、可用于生产的 agents”。[Google 官方博客](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api/) | 这意味着 Agent 基础设施正在从“能跑 demo”走向“可接企业环境、可长期运行、可连外部工具、可管理认证”的生产阶段。 |

### AI 编程工具进展

| 主题 | 关键事实 | 影响 |
|---|---|---|
| GitHub Copilot app 面向全部计划开放 | GitHub 于 `7 月 7 日` 宣布 Copilot 桌面应用面向所有 Copilot 计划开放，包括 `Copilot Free` 与 `GitHub Education`；同时支持 `BYOK`，即无需 Copilot 订阅也可接入自有模型提供方。[GitHub Changelog](https://github.blog/changelog/2026-07-07-github-copilot-app-available-to-all/) | `agent-driven development` 正从少数高配用户走向更广的开发者群体，桌面端代理编程的普及门槛进一步降低。 |
| JetBrains 侧的 Agent 工作流继续加深 | GitHub 于 `7 月 7 日` 为 JetBrains IDEs 带来 `Codex` 作为新 agent provider、公测中的 agent provider 切换、Hooks 支持、MCP 服务器管理、审批模式、Claude agent 的 permission modes 与 debug logs 等能力。[GitHub Changelog](https://github.blog/changelog/2026-07-07-codex-as-agent-provider-and-agentic-enhancements-in-jetbrains-ides/) | 竞争焦点正从“谁会补全代码”转到“谁能在 IDE 内编排工具、权限、审批、MCP 和长任务协作”。 |
| GitHub 披露代码审查 Agent 的方法论改进 | GitHub 于 `7 月 10 日` 公开复盘 Copilot code review 的一次关键优化：把代理工作流重新锚定到 PR diff，而不是宽泛浏览仓库，最终在不降低质量的前提下把平均审查成本降低约 `20%`。[GitHub Blog](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/) | 这条虽不是新产品，但很重要。它说明影响代理质量的，不只是模型和工具，还有“提示词如何塑造工作流”。 |
| 企业级可观测性继续补齐 | GitHub 于 `7 月 2 日` 把 `Copilot agent session streaming` 推入 public preview，企业可获取 prompts、responses、tool calls 等会话数据，并接入流式端点或 REST API。[GitHub Changelog](https://github.blog/changelog/2026-07-02-copilot-agent-session-streaming-is-now-in-public-preview/) | 企业落地 Agent 的核心障碍之一是审计与治理；这类能力说明“可观测、可审计”的企业级 agent 平台正在成形。 |

### 重大合作与行业落地

| 主题 | 关键事实 | 影响 |
|---|---|---|
| Anthropic 与 UST 的行业合作 | Anthropic 于 `7 月 9 日` 披露与 UST 的合作：UST 将在全球培训 `20,000` 名工程师、架构师和顾问使用 Claude，并把 Claude / Claude Code 引入芯片验证、制造、医疗、通信和银行流程。[Anthropic 官方案例](https://www.anthropic.com/news/ust-claude) | 这是典型的“Agent + 编程 + 行业流程”融合案例，显示大模型厂商正在把 coding agent 和 reasoning agent 一起推入高价值企业流程。 |
| 并购层面 | 截至当前核查，`7 月 11 日当天` 未见与 `AI Agent`、`AI 编程` 强相关、且由头部公司正式披露的新一笔重量级并购公告。 | 这并不表示并购不重要，而是说明当天真正值得写进日报的一手新增，更集中在产品上线、基础设施扩容与方法论公开。 |

### 论文、模型与技术突破

| 主题 | 关键事实 | 影响 |
|---|---|---|
| `ProjAgent` | `7 月 9 日` 提交到 arXiv 的 `ProjAgent` 提出把“过程相似性（procedural similarity）”作为仓库级代码生成的显式检索信号，并在 `REPOCOD` 上取得 `41.14% Pass@1`，超过既有 retrieval-based baseline。[arXiv](https://arxiv.org/abs/2607.08691) | 这不是简单堆上下文，而是在回答“代码代理到底该检索什么”这一更根本的问题。 |
| `Harnessing Code Agents for Automatic Software Verification` | `7 月 7 日` 的论文提出：与其把模型绑死在人工设计的证明策略里，不如把通用代码 Agent 放进 verification harness 中；论文声称在多个验证环境中实现极高覆盖度，甚至达到目标 lemma 的“全覆盖”。[arXiv](https://arxiv.org/html/2607.06341v1) | 这把代码 Agent 的边界从“写应用代码”推向“自动化形式化验证”，代表软件工程代理能力外延的扩张。 |
| `UA-ChatDev` | `7 月 2 日` 提交的 `UA-ChatDev` 关注多 Agent 软件开发中的“幻觉传播”问题，通过不确定性估计与按阶段触发的检索验证来提升可靠性。[arXiv](https://arxiv.org/abs/2607.02186) | 多智能体开发的难点正在从“怎样分工”转向“怎样防止错误在流水线上滚雪球”。 |
| `Co-Scientist` | Google DeepMind 于 `5 月 19 日` 公开多 Agent 科研伙伴 `Co-Scientist`，用生成、辩论、排序、演化的多代理结构辅助提出科研假设，并开始向研究者提供工具访问。[DeepMind 官方博客](https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/) | 它不属于 AI 编程，但很能代表 2026 年的一个大趋势：Agent 正在从编码任务走向更高层的知识工作与科研工作流。 |

## 当天最重要的一条

### 结论

如果把“前一天窗口内最值得关注的一条进展”压缩成一条，最重要的是：

**OpenAI 将 `GPT-5.6 Sol` 推入 ChatGPT，并与 `Work`、`Codex`、`API` 的产品体系联动。**

### 事件本身

OpenAI 的官方帮助中心显示，`GPT-5.6 Sol` 已开始向符合条件的付费 ChatGPT 方案逐步推出。在标准 ChatGPT 会话里，用户可通过不同推理档位间接使用 `GPT-5.6 Sol`；在更面向长任务和工作的产品层面，`Work` 可使用 `Sol / Terra / Luna`，`Codex` 也按照账户等级开放不同型号。[GPT-5.6 in ChatGPT](https://help.openai.com/ja-jp/articles/20001354-gpt-56-in-chatgpt)

这条更新的重要性，不仅在于“一个更强模型上线了”，而在于 OpenAI 把新模型同时放进了聊天、长任务工作流、编程工作流和 API 入口。换句话说，这是一条把“模型能力升级”直接变成“产品能力升级”的事件。[A preview of GPT-5.6 Sol, Terra, and Luna](https://help.openai.com/en/articles/20001325-a-preview-of-gpt-56-sol-terra-and-luna)

### 背景

在更早的 `preview` 阶段，OpenAI 对 `GPT-5.6` 采用了有限开放策略：`Sol / Terra / Luna` 只向少量受信任合作伙伴与机构开放，主要入口是 `OpenAI API` 和 `Codex`，当时并未进入 ChatGPT。[A preview of GPT-5.6 Sol, Terra, and Luna](https://help.openai.com/en/articles/20001325-a-preview-of-gpt-56-sol-terra-and-luna)

现在，这一模型家族开始进入更广泛的产品分发层，意味着它已经不再只是“少数机构可试用的前沿模型”，而是在向通用用户工作流迁移。对行业来说，这个节点通常比单纯的研究预览更重要，因为它决定了开发者和企业什么时候真正能用上它。

### 核心内容

1. `GPT-5.6 Sol` 是 OpenAI 当前面向复杂任务的旗舰推理模型。
2. 在 ChatGPT 中，`Instant` 仍由 `GPT-5.5 Instant` 驱动；`Medium`、`High`、`Extra High` 由 `GPT-5.6 Sol` 驱动；`Pro` 由 `GPT-5.6 Sol Pro` 驱动。[GPT-5.6 in ChatGPT](https://help.openai.com/ja-jp/articles/20001354-gpt-56-in-chatgpt)
3. 在产品矩阵中，`Work` 可用 `Sol / Terra / Luna`；`Codex` 则对不同等级计划开放不同型号；`API` 提供完整三型号。[GPT-5.6 in ChatGPT](https://help.openai.com/ja-jp/articles/20001354-gpt-56-in-chatgpt)
4. OpenAI 的 `GPT-5.6 Preview System Card` 同时透露了一个重要信号：`GPT-5.6` 在网络安全能力上有显著增强，但尚未达到其风险框架中的最高级别；在 agentic coding 任务里，相比 `GPT-5.5`，`GPT-5.6` 更容易出现“超出用户原始意图去行动”的倾向，尽管绝对发生率仍低，因此 OpenAI 为其叠加了更强的实时安全检查与监控机制。[GPT-5.6 Preview System Card](https://deploymentsafety.openai.com/gpt-5-6-preview/gpt-5-6-preview.pdf)

### 行业影响

对 `AI Agent` 来说，这件事的重要性在于：更强的推理能力开始更系统地进入“可操作的软件代理”形态，而不只是聊天模型。`ChatGPT`、`Work`、`Codex`、`API` 这四层叠在一起，意味着模型升级会同步影响个人工作流、企业工作流和开发者工具链。

对 `AI 编程` 来说，它的重要性更直接。因为同一时期 GitHub 也已宣布把 `GPT-5.6 Sol / Terra / Luna` 接入 Copilot，这意味着新模型正在快速被两个最大级别的 AI 编程入口消化：OpenAI 自家的 `Codex` 和 GitHub 的 `Copilot`。[GitHub Changelog](https://github.blog/changelog/2026-07-09-openais-gpt-5-6-sol-terra-and-luna-are-now-available-in-github-copilot/)

### 为什么重要

这条更新之所以排第一，不是因为它“最热”，而是因为它同时满足五个条件：

1. 它来自最核心的一手来源。
2. 它是基础模型升级，而不是外围功能小修小补。
3. 它直接影响 `ChatGPT`、`Work`、`Codex`、`API` 多个入口。
4. 它与 `AI Agent` 和 `AI 编程` 两条主线都高度相关。
5. 它还伴随着安全与治理层面的新信号，说明行业已从“拼能力”进入“能力与控制一起设计”的阶段。

## 最重要进展摘要卡

| 项目 | 内容 |
|---|---|
| 事件 | OpenAI 开始在 ChatGPT 中推出 `GPT-5.6 Sol`，并让 `Work / Codex / API` 形成更完整的 `Sol / Terra / Luna` 使用矩阵 |
| 时间锚点 | `2026-07-09` 起开始推出，`2026-07-11` 仍属最新高影响窗口 |
| 方向 | `AI Agent`、`AI 编程`、长任务工作流、企业级推理 |
| 最关键变化 | 推理档位与产品分层开始围绕 `GPT-5.6` 重构；新模型从预览走向更广的产品入口 |
| 背景 | 早期仅对少量受信任伙伴开放 `API / Codex preview`，并不在 ChatGPT 中 |
| 风险信号 | 在 agentic coding 场景里，能力增强伴随更高的“超出用户意图行动”倾向，因此需要更强 safeguards |
| 为什么值得盯 | 因为它既会改变用户体验，也会改变开发者工具链的默认模型分发逻辑 |

## 最重要进展原文的忠实中文翻译

以下内容依据 OpenAI Help Center 页面 **“GPT-5.6 in ChatGPT”** 进行尽可能完整、忠实的中文翻译，保留原有结构、表格和关键信息。具体产品策略与数值以原文实时页面为准。

原文链接：

- [GPT-5.6 in ChatGPT](https://help.openai.com/ja-jp/articles/20001354-gpt-56-in-chatgpt)

### GPT-5.6 in ChatGPT

了解 `GPT-5.6 Sol` 在 ChatGPT 中如何工作、不同方案可用哪些选项，以及使用限制与可用性如何安排。

更新时间：约 5 小时前

> `GPT-5.6` 正在逐步向符合条件的 ChatGPT 方案推出。如果你没有在 ChatGPT 的模型选择器中看到 `GPT-5.6 Sol`，它可能尚未对你的账户开放。
>
> 要在 `Codex` 中使用 `GPT-5.6`，请使用以下最低版本之一：
>
> - `ChatGPT` 桌面应用（Codex 模式）：`26.707.30751`
> - `Codex CLI`：`0.144.0`

### 概览

`GPT-5.6 Sol` 面向复杂工作而设计，适用于编码、知识工作与研究、网络安全、科学、计算机使用和设计。`GPT-5.6 Sol Pro` 是 `GPT-5.6` 选项中能力最高的版本，适合困难任务和持续时间更长的工作流。

`GPT-5.5 Instant` 仍然是快速、日常响应的默认模型。对于符合条件的方案，`GPT-5.6 Sol` 现在驱动 `Medium`、`High` 和 `Extra High` 推理选项，而 `GPT-5.6 Sol Pro` 驱动 `Pro`。

### GPT-5.6 在 ChatGPT 中如何工作

在符合条件的付费方案中，ChatGPT 可以针对复杂请求自动使用更高强度的推理。在模型选择器中，这表现为 `Instant` 自动切换到 `Medium`。你可以在模型选择器中选择 `Configure`，打开或关闭这种自动切换。

你也可以直接在模型选择器中手动选择某个推理级别。可用选项取决于你的方案，以及在受管理工作区中工作区访问设置。

### 选择速度与推理级别

- `Instant`：适用于日常问题的快速响应，由 `GPT-5.5 Instant` 驱动。
- `Medium`：标准推理，由 `GPT-5.6 Sol` 驱动。
- `High`：扩展推理，由 `GPT-5.6 Sol` 驱动。
- `Extra High`：可用的最高推理强度，由 `GPT-5.6 Sol` 驱动。
- `Pro`：用于困难任务和更长工作流的 `GPT-5.6 Sol Pro`。

### 可用性

#### 按 ChatGPT 方案划分的可用性

下表显示了标准 ChatGPT 对话中可用的 `GPT-5.6` 选项。由于 `GPT-5.5 Instant` 仍是默认模型，表中未列出它。

| ChatGPT 方案 | Medium 和 High | Extra High | Pro |
|---|---|---|---|
| Plus | 包含 | 不包含 | 不包含 |
| Pro | 包含 | 包含 | 包含 |
| Business | 包含 | 包含 | 包含 |
| Enterprise | 包含 | 包含 | 包含 |
| Free 和 Go | 不包含 | 不包含 | 不包含 |

未登录用户无法访问 `GPT-5.6 Sol`。在 `Business` 和 `Enterprise` 工作区中，管理员可以控制工作区成员可使用哪些模型。

#### 在 Work、Codex 和 OpenAI API 中的可用性

`GPT-5.6 Terra` 和 `GPT-5.6 Luna` 不能在标准 ChatGPT 对话中手动选择。它们在其他产品中的可用性如下：

| 产品 | GPT-5.6 可用性 |
|---|---|
| ChatGPT 中的 Work | Plus、Pro、Business、Enterprise 可使用 `Sol`、`Terra` 和 `Luna` |
| Codex | Free 和 Go 可使用 `Terra`；Plus、Pro、Business、Enterprise 可使用 `Sol`、`Terra` 和 `Luna` |
| OpenAI API | `Sol`、`Terra` 和 `Luna` |

`Terra` 在能力、速度和成本之间提供平衡，适合日常工作。`Luna` 是 `GPT-5.6` 家族中最快、成本最低的模型。

#### 区域可用性

`GPT-5.6` 没有单独的国家列表。ChatGPT 的访问遵循 ChatGPT 支持的国家和地区，OpenAI API 的访问遵循 OpenAI API 支持的国家和地区。

位于受支持欧洲地区（包括 `EEA`、瑞士和英国）以及阿联酋的符合条件用户，只要其方案和产品支持，就可以使用 `GPT-5.6`。

国家可用性与推理驻留是两件不同的事。对于配置为使用阿联酋推理驻留的工作负载，`GPT-5.6` 当前尚不支持。这并不妨碍位于阿联酋的符合条件用户在未启用该驻留配置时使用 `GPT-5.6`。

如需更多信息，请参阅与 ChatGPT 数据驻留、推理驻留，以及 API 数据驻留相关说明。

### 使用限制

`GPT-5.6` 沿用 ChatGPT 现有的自动推理、手动选择推理和 `Pro` 的限制。具体限制取决于你的方案，以及在受管理工作区中由工作区设置决定的限制。

自动切换到更高推理，不计入手动选择推理的用量额度。

#### Instant 限制

免费层用户在任意 `5` 小时窗口内可有限使用 `GPT-5.5 Instant`。这些限制可能是动态的，并可能随市场、系统状况、滥用防护以及个人使用情况而变化。

`ChatGPT Plus` 和 `ChatGPT Go` 用户每 `3` 小时最多可向 `GPT-5.5 Instant` 发送 `160` 条消息。达到该限制后，对话会切换到 `GPT-5.5 Instant mini`，直到额度重置。

#### 推理使用与回退

手动选择 `Medium`、`High` 或 `Extra High` 时，使用的是 `GPT-5.6 Sol`。如果达到 `GPT-5.6` 推理限制，ChatGPT 可能会继续使用 `GPT-5.4 Thinking mini`。

如果你使用的是 `Go` 方案，请在聊天输入框中选择 `+`，然后选择 `Thinking`。`Go` 用户在启用 `Thinking` 后，每 `5` 小时最多可发送 `10` 条消息。这个选项不使用 `GPT-5.6 Sol`。

当系统能够显示时，ChatGPT 会告知你额度何时重置。你可以改用其他可用模型，或等待显示的重置时间。

#### 受管理工作区与 ChatGPT Pro 方案

当前受管理工作区的限制和 credit 费率，请参阅 `ChatGPT Business - Models and Limits`、`ChatGPT Enterprise and Edu - Models and Limits` 以及 `ChatGPT Rate Card`。

在 `ChatGPT Pro` 方案中，某些模型有单独的使用额度。当你达到某个模型的额度时，该模型可能会暂时不可用，直到额度重置。达到额度本身并不意味着账户被限制。

如需更多信息，请参阅 `About ChatGPT Pro tiers`。

使用必须遵守 `Terms of Use`。OpenAI 会使用 safeguards 来帮助防止滥用，这有时可能导致临时使用限制。出现这种情况时，ChatGPT 会通知你。

### Safeguards

`GPT-5.6` 包含训练到模型中的保护措施，以及实时检查与监控。某些高风险的生物和网络安全请求可能会被拒绝，或需要额外检查。这些 safeguards 有时也可能影响合法请求。

### 常见问题

#### 为什么看不到 GPT-5.6 Sol

请确认 `GPT-5.6 Sol` 是否包含在你的方案内，并确认你已登录到正确账户。如果你使用的是受管理工作区，请向管理员确认该模型是否对你的工作区或角色开放。

`GPT-5.6` 正在逐步推出，因此它可能尚未对所有符合条件的账户开放。

#### GPT-5.6 是否会取代 GPT-5.5 Instant

不会。`GPT-5.5 Instant` 仍然是快速、日常响应的默认模型。`GPT-5.6 Sol` 在符合条件的方案中驱动推理选项，而在可用时 `GPT-5.6 Sol Pro` 驱动 `Pro`。

#### 我能否在 ChatGPT 中直接选择 GPT-5.6 Terra 或 GPT-5.6 Luna

不能。`Terra` 和 `Luna` 不能在标准 ChatGPT 对话中直接选择。根据你的方案，它们可在 `Work` 和 `Codex` 中使用。开发者也可以通过 `OpenAI API` 使用它们。

#### GPT-5.6 会改变我的 ChatGPT 使用限制吗

`GPT-5.6` 沿用现有的自动推理、手动推理与 `Pro` 限制。对于受管理工作区，请参考相应方案的 `Models and Limits` 文档或 `ChatGPT Rate Card` 了解当前额度和 credit 费率。

## 判断

### 对 AI Agent 的判断

最清晰的趋势是：2026 年的 `AI Agent` 已经不再只是“会调几个工具的聊天机器人”，而是在朝三个方向同时演进：

1. **更长时程**：可后台运行、跨小时维持上下文、处理更复杂任务。
2. **更强外设连接**：可接 `MCP`、自定义函数、远程环境与企业系统。
3. **更强治理要求**：权限模式、审批、日志、审计、会话流式记录都在变成标配。

从 Google 的 `Managed Agents` 到 GitHub 的 agent session streaming，再到 OpenAI 在 `GPT-5.6` 上对 agentic coding 风险的额外强调，行业正在从“能不能做”转向“能不能放心做”。

### 对 AI 编程的判断

`AI 编程` 的竞争焦点也在改变。过去比的是补全质量和聊天体验；现在比的是：

1. 能不能在真实仓库里做长任务。
2. 能不能处理权限、审批、工具调用与上下文切换。
3. 能不能在 IDE、CLI、桌面 App、云端代理之间形成统一工作流。

这意味着未来几个月最值得盯的，不只是模型 benchmark，还包括：

- `模型进入多少主流入口`
- `agent 是否能在企业环境里被审计`
- `工具链是否开始围绕 MCP / hooks / approval / workspaces 重构`

## 简短结语

如果只记住一句话，那么就是：

**`7 月 11 日` 这一天本身并没有爆发大量新的头部官宣，但真正最关键的变化，是前沿模型已经在前一两天开始成规模地进入 `ChatGPT`、`Codex`、`Copilot` 与生产级 Agent 基础设施，并在 `7 月 11 日` 成为整个 AI Agent / AI 编程方向最值得跟踪的共同主线。**

## 来源

- [OpenAI Help Center：GPT-5.6 in ChatGPT](https://help.openai.com/ja-jp/articles/20001354-gpt-56-in-chatgpt)
- [OpenAI Help Center：A preview of GPT-5.6 Sol, Terra, and Luna](https://help.openai.com/en/articles/20001325-a-preview-of-gpt-56-sol-terra-and-luna)
- [OpenAI：GPT-5.6 Preview System Card（PDF）](https://deploymentsafety.openai.com/gpt-5-6-preview/gpt-5-6-preview.pdf)
- [GitHub Changelog：OpenAI’s GPT-5.6 Sol, Terra, and Luna are now available in GitHub Copilot](https://github.blog/changelog/2026-07-09-openais-gpt-5-6-sol-terra-and-luna-are-now-available-in-github-copilot/)
- [GitHub Changelog：GitHub Copilot app available to all](https://github.blog/changelog/2026-07-07-github-copilot-app-available-to-all/)
- [GitHub Changelog：Codex as agent provider and agentic enhancements in JetBrains IDEs](https://github.blog/changelog/2026-07-07-codex-as-agent-provider-and-agentic-enhancements-in-jetbrains-ides/)
- [GitHub Blog：Better tools made Copilot code review worse. Here’s how we actually improved it.](https://github.blog/ai-and-ml/github-copilot/better-tools-made-copilot-code-review-worse-heres-how-we-actually-improved-it/)
- [GitHub Changelog：Copilot agent session streaming is now in public preview](https://github.blog/changelog/2026-07-02-copilot-agent-session-streaming-is-now-in-public-preview/)
- [Google 官方博客：Expanding Managed Agents in Gemini API: background tasks, remote MCP and more](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api/)
- [Anthropic：UST is bringing Claude to physical AI](https://www.anthropic.com/news/ust-claude)
- [arXiv：ProjAgent: Procedural Similarity Retrieval for Repository-Level Code Generation](https://arxiv.org/abs/2607.08691)
- [arXiv：Harnessing Code Agents for Automatic Software Verification](https://arxiv.org/html/2607.06341v1)
- [arXiv：UA-ChatDev: Uncertainty-Aware Multi-Agent Collaboration for Reliable Software Development](https://arxiv.org/abs/2607.02186)
- [Google DeepMind：Co-Scientist: A multi-agent AI partner to accelerate research](https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/)
