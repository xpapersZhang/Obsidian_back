# 2026-06-24 AI 领域进展整理

> 观察窗口：以北京时间 `2026-06-24` 为主，优先采用官方博客、产品页、发布说明、公司公告、研究页面与论文原文。  
> 结论先行：这一天在 **AI Agent** 与 **AI 编程** 方向上，真正达到“重磅新增”级别、且能被一手公开来源清晰坐实的事件并不多。最值得关注的一条，是 **Anthropic 发布 `Claude Tag`**：它把 Claude 从“单人对话式编码助手”推进到“可在团队频道里被多人共同调度、长期记忆、异步跟进、主动提醒的协作型 Agent”。<sup><a href="#cite-1">[1]</a></sup>

## 分类摘要

### 团队协作型 Agent

- **昨日最重要进展：Anthropic 推出 `Claude Tag`。** 官方将其定义为“团队与 Claude 协作的新方式”，首发落在 Slack 中，让 Claude 以团队成员身份加入频道、访问被授权的工具与数据，随后被任何成员通过 `@Claude` 委派任务。它不仅能在频道中积累上下文，还能为未来任务做规划，并在开启 ambient 行为后主动提醒、自动跟进未解决线程。<sup><a href="#cite-1">[1]</a></sup>
- 这条发布的重要性在于，它把 Agent 的主要使用单位从“个人会话”改成了“团队工作流”。官方原文明确把它描述为 **Claude Code 演进的开端**，并披露 Anthropic 内部产品团队已有 `65%` 的代码由内部版 Claude Tag 生成，说明“群组可见、多人共享、持续在线”的 Agent 协作模式正在从实验走向组织级实践。<sup><a href="#cite-1">[1]</a></sup>

### AI 编程进入“并行委派”阶段

- Anthropic 在 `Claude Code` 产品页对编码 Agent 的定义已经非常明确：系统会读取整个代码库、跨文件改动、运行测试，并交付可提交代码；开发者的角色则越来越偏向架构、方向控制与并行管理多个 Agent。页面给出的企业案例也都集中在“整段工作委派”而非“代码补全”上，例如 Stripe、Wiz、Rakuten 的迁移、重构与交付周期压缩案例。<sup><a href="#cite-2">[2]</a></sup>
- OpenAI 关于 Codex 的研究进一步说明，这不是单家公司的叙事包装。论文指出，`2026` 年上半年 Codex 活跃用户增长超过 `5` 倍，超过 `10%` 的用户在每周某些时点会同时管理 `3` 个或更多并发 Codex Agent，`26.6%` 的用户已开始使用 skills 复用复杂工作流。<sup><a href="#cite-3">[3]</a></sup>

### 平台化与工作流基础设施

- 尽管 `6 月 24 日` 当天没有同等级的大型编码模型发布，但 `6 月` 上旬连续出现的平台信号非常一致：GitHub 在 Build 2026 上推出 **Copilot app** 作为 agent-native 桌面工作台，强调多会话并行、Canvas 可视化工作面、沙箱执行、代码审查与云端自动化的统一控制中心。<sup><a href="#cite-4">[4]</a></sup>
- GitHub 同月还把 **Agentic Workflows** 推向公测预览，让团队用自然语言 Markdown 定义自动化，再编译成标准 GitHub Actions YAML，把 issue 分诊、CI 故障分析、文档更新等推理型任务直接嵌入工程流水线。它的重点不只是“能不能自动化”，而是“能否在现有 runner、权限与策略边界内安全自动化”。<sup><a href="#cite-5">[5]</a></sup>
- Microsoft 的 `azure-functions-skills` 预览也印证了同一方向：平台厂商正在为通用编码 Agent 补齐“面向特定栈的技能层”，把安全默认值、MCP 配置、脚手架、诊断与部署流程打包给 Copilot CLI、Claude Code、Codex CLI、VS Code 等宿主使用。<sup><a href="#cite-7">[7]</a></sup>

### 工具趋势与组织含义

- OpenAI `Codex changelog` 显示，近期演进重点集中在 **长任务持续推进、浏览器与电脑操作、插件与技能分发、远程控制、移动端接力、企业权限控制** 等能力，而不是单一的代码生成精度宣传。这意味着主战场正从“写一段代码”转向“让 Agent 在更长链路上代表人完成工作”。<sup><a href="#cite-6">[6]</a></sup>
- 结合 Anthropic、OpenAI、GitHub 与 Microsoft 的公开材料，可以看到一个一致趋势：**编码 Agent 正在被重构为“工作流系统”而非“IDE 插件”**。核心竞争点从补全速度，转向并发委派、上下文积累、技能封装、权限治理、可验证执行与跨工具协同。<sup><a href="#cite-1">[1]</a></sup><sup><a href="#cite-3">[3]</a></sup><sup><a href="#cite-4">[4]</a></sup><sup><a href="#cite-5">[5]</a></sup><sup><a href="#cite-7">[7]</a></sup>

## 最重要进展

### 事件本身

北京时间 `2026-06-24` 观察窗口内，最值得重点关注的是 **Anthropic 发布 `Claude Tag`**。官方把它描述为“团队与 Claude 协作的新方式”，初始形态部署在 Slack 中，Claude 作为团队成员加入频道，获取管理员授权的频道、工具、数据，甚至代码库访问权后，由频道成员直接通过 `@Claude` 发起委派。<sup><a href="#cite-1">[1]</a></sup>

### 背景

这条发布不是孤立功能更新，而是 Anthropic 对其编码与工作 Agent 路线的延伸。`Claude Code` 已经把“跨文件编辑、执行命令、运行测试、交付可提交代码”定义为产品基线，而 `Claude Tag` 则把这种能力从单开发者终端，推进到多人共享的协作上下文。Anthropic 甚至在原文中直接写明：**Claude Tag 是 Claude Code 演进的开端**。<sup><a href="#cite-1">[1]</a></sup><sup><a href="#cite-2">[2]</a></sup>

### 核心内容

- **多人共享同一个 Agent**：在同一 Slack 频道中，只有“一个 Claude”与所有人互动，成员可以接力上下文，而不是每人维持一个私有会话。<sup><a href="#cite-1">[1]</a></sup>
- **持续积累上下文与记忆**：Claude 会随着频道活动逐步形成对工作背景的理解；若获得授权，还能从其他频道或数据源学习，但不会泄露私有频道内容。<sup><a href="#cite-1">[1]</a></sup>
- **具备主动性与异步性**：开启 ambient 行为后，它可以主动提醒、跨线程追踪任务状态，也能把任务分解后在数小时或数天内自主推进。<sup><a href="#cite-1">[1]</a></sup>
- **面向组织治理设计**：管理员决定它在哪些频道拥有哪些工具和数据访问权；记忆与身份被限制在管理员划定的频道边界内；组织和单频道都可设置 token 花费上限，并查看完整操作日志。<sup><a href="#cite-1">[1]</a></sup>

### 行业影响

这条发布把 Agent 的落点从“个人提效”推到“团队协作基础设施”。过去一代 AI 编程工具更多围绕 IDE、CLI 和个人工作站展开；`Claude Tag` 则让 Agent 直接进入 Slack 这样的协同中枢，成为一个长期在线、可多成员共同调度的“虚拟同事”。如果这一模式跑通，企业内部很多原本依赖会议、线程、手工跟进的工作，都可能被重写为“在共享频道中委派给 Agent，再由人类审查与纠偏”的流程。<sup><a href="#cite-1">[1]</a></sup><sup><a href="#cite-4">[4]</a></sup>

### 为什么重要

它重要，不只是因为又多了一个聊天入口，而是因为它清楚揭示了下一阶段 Agent 的产品形态：

- 从 **单轮问答** 转向 **持续性任务执行**
- 从 **个人助手** 转向 **团队级共享执行体**
- 从 **代码补全** 转向 **跨工具、跨线程、跨时段的工作委派**
- 从 **单 Agent** 转向 **一个人同时调度多个 Agent**

这与 OpenAI 对 Codex 使用数据的观察完全同向：重度用户已经开始并发运行多个 Agent，并把 Agent 当作工作流系统来组织任务。`Claude Tag` 的意义，在于 Anthropic 把这种趋势直接产品化、团队化、协作化了。<sup><a href="#cite-1">[1]</a></sup><sup><a href="#cite-3">[3]</a></sup>

## 最重要进展摘要卡

| 项目 | 内容 |
|---|---|
| 事件 | Anthropic 发布 `Claude Tag` |
| 官方日期 | `2026-06-23`（Anthropic 官网标注；在中国时区落入 `2026-06-24` 观察窗口） |
| 类型 | 产品发布 / 协作型 Agent |
| 核心变化 | Claude 从个人会话式助手升级为可在 Slack 频道中被多人共享、授权、记忆、异步委派与主动提醒的团队 Agent |
| 直接受益人群 | 工程、产品、支持、数据与跨职能协作团队 |
| 关键能力 | 频道级共享上下文、长期记忆、主动提醒、任务异步推进、可控权限与审计 |
| 官方披露信号 | Anthropic 表示内部产品团队已有 `65%` 的代码由内部版 Claude Tag 生成 |
| 判断 | 这是“团队级 Agent 工作流”产品化的一个明确信号，重要性高于单点功能更新 |

## 官方原文中文逐字翻译稿

> 说明：以下内容基于 Anthropic 官方文章 **“Introducing Claude Tag”** 逐段忠实翻译，尽量保留原文信息、层级与表达结构；为保证中文可读性，仅做少量语序调整，不改变原意。<sup><a href="#cite-1">[1]</a></sup>

### 产品

## 推出 Claude Tag

`2026 年 6 月 23 日`

Claude Tag 是团队与 Claude 协作的一种新方式。

我们从 Slack 开始，Claude 可以作为团队成员加入其中。为 Claude 授予对选定频道的访问权限，并把它连接到你所选择的工具、数据，甚至代码库。随后，频道中的任何人都可以通过 `@Claude` 提及它，并把任务委派给它，而自己专注于其他工作。Claude 会通过记住它所在频道中的相关信息来建立上下文，并且能够为未来完成任务做规划。<sup><a href="#cite-1">[1]</a></sup>

我们把 Claude Tag 视为 Claude Code 演进的开端：它让这个模型变得更具主动性，也让它更适合与整个团队一起工作。在 Anthropic，给 `@Claude` 打标签已经成为完成很多事情的主要方式之一。今天，内部版本的 Claude Tag 已经生成了我们产品团队 `65%` 的代码。同样的模式也正在迅速扩展到工程之外的领域：我们会通过给 Claude 打标签来追查产品指标和数据、处理支持工单，甚至帮助找出棘手 bug 的根本原因。<sup><a href="#cite-1">[1]</a></sup>

我们之所以在 Slack 上推出 Claude Tag，是因为 Slack 是团队与 AI 协作的自然场所，也是 Anthropic 日常工作的大量发生地。今天起，它将以 beta 形式向 Claude Enterprise 和 Team 客户开放。我们的目标是把它扩展到更广泛的工作场景，让团队能够在他们工作的许多其他地方给 `@Claude` 打标签。<sup><a href="#cite-1">[1]</a></sup>

### 与 @Claude 协作

如果你曾经使用过 Claude Code 或 Cowork，那么 Claude Tag 会让你感到熟悉。只要用简单的话语给 `@Claude` 一个请求，它就会把任务拆解成多个阶段，然后利用自己所能访问的工具逐步完成这些阶段。完成后，它会在 Slack 线程中回复自己创建出的结果。<sup><a href="#cite-1">[1]</a></sup>

不过，给 Claude 打标签还带来了一些新的优势：

**`@Claude` 是多人共享的。** 在一个给定的 Slack 频道中，只有一个 Claude 与所有人互动。这意味着任何人都可以看到它正在处理什么，也都可以从上一个人离开的地方继续对话。这使得“给 Claude 打标签”与在单个聊天里、或围绕单一任务工作非常不同，它更像是在与一个队友进行协作互动。<sup><a href="#cite-1">[1]</a></sup>

**`@Claude` 会随着时间学习。** 当 Claude 持续跟进它所在的频道时，它会逐渐对工作建立更多背景理解。这意味着用户不必一次又一次从头开始向它解释事情。如果获得授权，Claude 甚至还能自动从其他 Slack 频道和数据源中学习。（它不会从私有频道中汇报内容。）这使它能够获得完成最佳工作所需的那类默会知识。<sup><a href="#cite-1">[1]</a></sup>

**`@Claude` 会主动采取行动。** 如果启用了 “ambient” 行为，Claude 会主动向团队更新它认为你们可能需要知道的信息。它会从它所在的频道以及所连接的工具中标记出相关信息，也会对那些沉寂下来但尚未解决的线程或任务继续跟进。<sup><a href="#cite-1">[1]</a></sup>

**`@Claude` 支持异步工作。** 你可以把任务交给 Claude，然后把注意力转向其他优先事项，而它继续工作。它也可以为自己安排任务，在数小时或数天内自主推进一个项目。我们发现这对 Anthropic 特别有帮助：现在，我们把更多时间花在把任务并行委派给多个 Claude 上。<sup><a href="#cite-1">[1]</a></sup>

你也可以给 Claude 发送私信：它会私下回复你，并使用你已经设置好的个人工具和连接器。<sup><a href="#cite-1">[1]</a></sup>

### 开始使用

我们在设计 Claude Tag 时，考虑的是团队和组织：`@Claude` 对敏感数据以及任务专用工具的访问，可以被非常细致地控制。<sup><a href="#cite-1">[1]</a></sup>

为了启动它，系统管理员需要指定模型在什么频道中可以访问哪些工具和信息。可以把这理解为为不同用途创建不同的 Claude 身份：包括它的记忆在内的一切内容，都会被限制在管理员所定义的频道范围内。举例来说，为销售工作配置的模型，不会把记忆传递给为工程配置的模型；它也不会让工程师访问任何销售数据或工具。关于如何配置访问权限，可以在这里查看更多信息。<sup><a href="#cite-1">[1]</a></sup>

一旦权限设置完成，所有人都可以立刻开始打标签。管理员可以为组织整体以及单个频道设置 token 花费上限，并查看 `@Claude` 所做每一件事的日志，以及是谁提出了每个任务请求。<sup><a href="#cite-1">[1]</a></sup>

如果你是 Claude Enterprise 或 Team 客户，那么从今天起就可以在 beta 中使用 Claude Tag。要开始使用，请访问相应页面，并完成以下四个步骤：<sup><a href="#cite-1">[1]</a></sup>

1. 将 Claude Tag 与你的 Slack 工作区配对  
2. 赋予 Claude 访问你工具的权限  
3. 为你的组织设定每月花费上限  
4. 在一个私有频道中测试 Claude，确认其工作正常

Claude Tag 将取代现有的 `Claude in Slack` 应用。要进行迁移，管理员可以在 `30` 天内选择加入。对于符合条件的 Enterprise 与 Team 组织，我们会提供一笔启动积分，让整个公司都可以试用它。<sup><a href="#cite-1">[1]</a></sup>

Claude Tag 运行在 `Opus 4.8` 上。你可以阅读我们的文档和产品页面。<sup><a href="#cite-1">[1]</a></sup>

## 简短判断

如果只按“昨天的新东西”来筛，`2026-06-24` 这一天的高等级公开进展并不密集；但 **Claude Tag** 这一条足够重要，因为它不是普通的功能加法，而是在产品形态上把 Agent 从个人工具推向团队级协作系统。其余一线厂商在 `6 月` 上旬公开的产品与研究，也都在朝同一方向汇合：**并发运行多个 Agent、围绕技能与工作流组织任务、把安全与治理嵌入执行链路、让 Agent 直接进入企业协作与工程基础设施。**<sup><a href="#cite-1">[1]</a></sup><sup><a href="#cite-3">[3]</a></sup><sup><a href="#cite-4">[4]</a></sup><sup><a href="#cite-5">[5]</a></sup><sup><a href="#cite-6">[6]</a></sup><sup><a href="#cite-7">[7]</a></sup>

## Sources

<a id="cite-1"></a>[1] [官方] Anthropic, *Introducing Claude Tag*: 官方发布团队协作型 Claude Agent，强调多人共享、长期上下文、主动提醒与异步执行。  
https://www.anthropic.com/news/introducing-claude-tag

<a id="cite-2"></a>[2] [官方] Anthropic, *Claude Code by Anthropic*: 产品页定义 Claude Code 为可读代码库、跨文件修改、跑测试并提交代码的 agentic coding system，并给出企业采用案例。  
https://www.anthropic.com/product/claude-code

<a id="cite-3"></a>[3] [官方/研究] OpenAI, *The Shift to Agentic AI: Evidence from Codex*: 用 Codex 使用数据说明 agentic AI 的采用、并发、多技能工作流与非开发岗位扩散。  
https://cdn.openai.com/pdf/5d1e1489-21c0-43e4-9d42-f87efdbf0082/the-shift-to-agentic-ai-evidence-from-codex.pdf

<a id="cite-4"></a>[4] [官方] GitHub, *GitHub Copilot app: The agent-native desktop experience*: Build 2026 发布 Copilot app，强调多 Agent 并行、Canvas、沙箱与统一控制中心。  
https://github.blog/news-insights/product-news/github-copilot-app-the-agent-native-desktop-experience/

<a id="cite-5"></a>[5] [官方] GitHub, *GitHub Agentic Workflows is now in public preview*: 让自然语言 Markdown 工作流编译成 GitHub Actions YAML，并内建沙箱、完整性过滤与安全输出。  
https://github.blog/changelog/2026-06-11-github-agentic-workflows-is-now-in-public-preview/

<a id="cite-6"></a>[6] [官方] OpenAI, *Codex changelog*: `2026 年 6 月` 的 Codex 更新聚焦浏览器与电脑操作、迁移流程、插件、远程接力、企业控制与持续任务。  
https://developers.openai.com/codex/changelog?type=codex-cli

<a id="cite-7"></a>[7] [官方] Microsoft Azure SDK Blog, *Introducing azure-functions-skills: An AI-Era Workspace for Azure Functions (Preview)*: 为通用编码 Agent 提供 Azure Functions 专用技能、MCP、部署与诊断能力。  
https://devblogs.microsoft.com/azure-sdk/introducing-azure-functions-skills-ai-era-workspace/
