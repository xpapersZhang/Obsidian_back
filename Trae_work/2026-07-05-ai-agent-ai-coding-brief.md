# 2026-07-05 AI Agent 与 AI 编程进展日报

## 结论先行

截至本次检索，`2026-07-05` 当天在 `AI Agent` 与 `AI 编程` 方向，并未出现足够多、且由权威公开来源独立证实的行业级“新增头条”。更准确的判断是：`7 月 5 日` 更像是 `6 月中下旬这一轮 agent 工程化密集发布` 的消化期，而不是新一轮重大发布日。

因此，本报告采用两层结构：

- 第一层：严格按“前一天”口径，说明为何判断为“当天缺少足够重要的新进展”。
- 第二层：整理截至 `7 月初` 仍在持续发酵、且最值得跟踪的主线进展，明确标注原始发布日期，不把旧新闻冒充成当天新闻。

## 前一天判断

### 当天是否有足够重要的新进展

结论：**没有。**

原因主要有三点：

- 本轮检索覆盖了 OpenAI、Google、GitHub、Cursor、Anthropic 等主要官方博客、产品发布页、changelog 与文档页，但未检索到这些一线来源在 `2026-07-05` 当天发布足以定义行业方向的全新公告。
- 已能确认的重要更新，主要集中在 `2026-06-02` 到 `2026-06-30`：例如 GitHub Copilot cloud agent 自动化、Google Managed Agents、OpenAI 对 Codex 的非开发者扩展、Cursor 团队级 MCP 与移动端远程控制等。<sup><a href="#cite-1">[1]</a></sup><sup><a href="#cite-3">[3]</a></sup><sup><a href="#cite-5">[5]</a></sup><sup><a href="#cite-7">[7]</a></sup>
- 就“头部公司并购或重大合作”这一条线而言，本次检索未发现 `2026-07-05` 当天在 `AI Agent` 或 `AI 编程` 方向有新的行业级并购/合作公告达到必须写入日报头条的程度。

### 这意味着什么

如果严格按日报标准，`2026-07-05` 最重要的信息不是“某条新增发布”，而是：**AI Agent 与 AI 编程在这一天没有出现新的行业级拐点，市场仍在消化此前数周已经发生的产品化、工程化和平台化跃迁。**

## 主题分类摘要

### 产品发布与平台能力

1. **OpenAI 把 Codex 从“写代码工具”继续推向“跨角色工作平台”**。OpenAI 在 `2026-06-02` 宣布 Codex 已有每周超过 `500 万` 用户，并推出角色化插件、可分享的 `Sites` 以及面向内容/表格/幻灯片的 annotations，目标明显不再局限于开发者写代码，而是把 Codex 变成跨团队工作流执行层。<sup><a href="#cite-1">[1]</a></sup>
2. **Google 把“托管式 agent 基础设施”直接开放给开发者**。`Managed Agents in the Gemini API` 允许开发者用一次调用启动可推理、调工具、执行代码的远程 Linux agent，并用 `AGENTS.md`、`SKILL.md` 定义可版本化 agent。<sup><a href="#cite-3">[3]</a></sup>
3. **GitHub 把 Copilot cloud agent 从“PR 内工具”推进到“可计划、可研究、可自动运行的代理”**。GitHub 先在 `2026-04-01` 扩展 cloud agent 的研究、规划与 branch 工作流，再在 `2026-06-02` 上线 schedule / repository-event 触发自动化，说明编码 agent 正从“被动应答”走向“持续执行”。<sup><a href="#cite-5">[5]</a></sup><sup><a href="#cite-6">[6]</a></sup>
4. **Cursor 持续强化“云端异步执行 + 团队级分发 + 移动端遥控”**。其 `2026-06-17` 至 `2026-06-30` 的 changelog 先后加入云环境快照、云子代理、自动化技能、Team MCP 市场分发与 iOS 端 remote control，重点是把 agent 变成团队可部署、可远程操作、可长期运行的生产系统。<sup><a href="#cite-7">[7]</a></sup><sup><a href="#cite-8">[8]</a></sup>
5. **Anthropic 的 Claude Code 仍在快速补齐深层代理能力**。其 changelog 显示，`2026-06-12` 前后的版本已支持子代理再生成子代理、最多 5 层嵌套，并持续强化远程控制、模型治理、背景任务与团队环境管理。<sup><a href="#cite-9">[9]</a></sup>

**影响判断**：产品层面的共同方向已经非常明确，即 `agent ≠ 更会聊天的 IDE 助手`，而是正在变成 `带工具、带状态、带权限、带执行环境、可跨角色分发` 的工作系统。

### 协议、工具与工程化趋势

1. **MCP 与技能文件正在成为 coding agent 的事实标准接口层之一**。Google 在 `2026-04-01` 直接给出 `Gemini API Docs MCP` 和 `Agent Skills`，核心目的是解决模型训练数据过期导致的 SDK/API 过时问题，并给出“接入最新文档 + 注入最佳实践”的组合路径。<sup><a href="#cite-4">[4]</a></sup>
2. **团队级 MCP 分发开始平台化**。Cursor 在 `2026-06-30` 把 Team MCP server 分发到 cloud agents、agents window、IDE 与 CLI，降低团队统一配置与权限治理成本。<sup><a href="#cite-7">[7]</a></sup>
3. **Agent 定义文件化、版本化是明显主线**。Google 的 `AGENTS.md` / `SKILL.md`、OpenAI 的 role-specific plugins、Cursor 的技能和 Team Marketplace，本质上都在把“agent 行为”从 prompt 临时工转成可共享、可审计、可复用的软件资产。<sup><a href="#cite-1">[1]</a></sup><sup><a href="#cite-3">[3]</a></sup><sup><a href="#cite-7">[7]</a></sup>

**影响判断**：下一阶段竞争不只看模型能力，还要看谁能把 `文档上下文、工具调用、权限治理、组织分发` 变成稳定工程系统。

### 思想、观点与可量化证据

1. **最有分量的“观点型”材料来自 OpenAI 对 Codex 使用数据的研究**。`The Shift to Agentic AI: Evidence from Codex` 给出的结论不是抽象判断，而是基于大规模使用数据：`2026` 上半年 Codex 周活增长超过 `5 倍`；超过 `10%` 的用户每周会同时管理 `3 个及以上` 的 Codex agent；`26.6%` 的用户会使用 skills；个体用户中把任务委托给预计需要资深人类超过 `8 小时` 才能完成的比例，自年初以来增长近 `10 倍`。<sup><a href="#cite-2">[2]</a></sup>
2. 这份研究更重要的地方在于，它把“agentic AI 的真正变化”定义为 `delegated workflow`，也就是从“问模型”转向“把一段工作委托给模型去做”。<sup><a href="#cite-2">[2]</a></sup>

**影响判断**：行业现在最缺的不是“再多一个聊天框”，而是 `可委托、可监督、可并行、可复用` 的工作流层；而这恰好也是近几周各家产品更新最集中的方向。

### 核心技术与模型侧信号

1. **模型能力正在被重新包装成“可执行代理能力”而不是纯 benchmark 能力**。Google 把 `Gemini 3.5 Flash` 嵌到 Managed Agents / Antigravity agent；Anthropic 在 Claude Code changelog 中把模型升级与代理执行、背景任务、远程控制能力绑定发布。<sup><a href="#cite-3">[3]</a></sup><sup><a href="#cite-9">[9]</a></sup>
2. **模型与工具之间的边界继续模糊**。GitHub、OpenAI、Cursor、Google 都在把“模型选择、工具调用、文件系统、云执行环境、权限审批”封进统一 agent 运行时，意味着用户接触到的产品单元不再是模型，而是一个 `agent runtime`。<sup><a href="#cite-1">[1]</a></sup><sup><a href="#cite-3">[3]</a></sup><sup><a href="#cite-5">[5]</a></sup><sup><a href="#cite-7">[7]</a></sup>

### 并购与重大合作

严格按 `2026-07-05` 当天口径，**未检索到必须列为头条的 AI Agent / AI 编程方向重磅并购或重大合作新增**。相较之下，真正更值得关注的是产品平台之间围绕插件、MCP、运行时和企业工作流入口的生态争夺。

## 当天最重要的一条进展

### 判断

**当天最重要的一条“进展”其实是：没有出现足够重要的新头条，行业焦点仍然停留在上一轮 agent 工程化升级的延续影响上。**

如果必须从“截至 7 月初仍最重要的延续性进展”里选一条作为本日报的重点，那么最值得详细展开的是：

> **OpenAI 在 `2026-06-02` 发布的《Codex for every role, tool, and workflow》**。<sup><a href="#cite-1">[1]</a></sup>

### 事件本身

OpenAI 宣布 Codex 每周用户超过 `500 万`，并明确把其定位从开发工具扩展到面向分析师、市场、运营、设计、研究、投资、投行等非开发角色的跨职能工作平台；同时推出 `6` 个角色化插件、`Sites` 预览和更适用于文档/表格/幻灯片的 annotations。<sup><a href="#cite-1">[1]</a></sup>

### 背景

这条更新的重要性不在“又加了几个功能”，而在它承认并推动了一个更大的趋势：`AI 编程 agent` 正在外溢为 `知识工作 agent`。OpenAI 自己后续的使用研究也表明，非开发者已占 Codex 用户的约 `20%`，且增长速度超过开发者的 `3 倍`；同时 agentic AI 使用正在快速增加，并逐步从咨询式使用转向委托式执行。<sup><a href="#cite-1">[1]</a></sup><sup><a href="#cite-2">[2]</a></sup>

### 核心内容

这次更新至少包含四个关键信号：

1. **角色化插件**：把 app、skills、instructions、workflow 打包成针对分析、创意、销售、产品设计、二级市场投资、投行等角色的现成工作包。<sup><a href="#cite-1">[1]</a></sup>
2. **Sites**：让 Codex 直接生成可分享的交互式网站/应用，意味着 agent 的输出不再局限于代码 diff 或文档，而是可以直接成为团队协作入口。<sup><a href="#cite-1">[1]</a></sup>
3. **Annotations**：把“选中局部再修改”的精修方式从代码和 Markdown 扩展到内容、表格、幻灯片，降低非程序员使用门槛。<sup><a href="#cite-1">[1]</a></sup>
4. **生态位上移**：OpenAI 不再只争夺 IDE 或 terminal 入口，而是在争夺跨部门工作流执行层。<sup><a href="#cite-1">[1]</a></sup>

### 行业影响

- 对 `AI Agent` 赛道：这说明领先厂商的竞争重点正在从“谁回答得更聪明”转向“谁更能接入真实工具、适配角色、形成工作闭环”。
- 对 `AI 编程` 赛道：coding agent 不再是独立垂类，而正在成为更大工作代理平台的第一落地点。
- 对企业软件生态：插件、MCP、skills、agent definition files、hosted runtime、approval/policy control 会比单点模型分数更能决定落地。

### 为什么重要

这条更新重要，不是因为它是 `7 月 5 日` 当天发布的，而是因为它最能解释为什么 `7 月 5 日` 当天即便没有新头条，市场依然处在高强度变化中：**行业已经从“是否需要 agent”转入“如何把 agent 嵌入真实工作系统”阶段。**

## 这条重点进展的摘要信息

| 项目 | 内容 |
|---|---|
| 标题 | `Codex for every role, tool, and workflow` |
| 发布方 | OpenAI |
| 原始发布日期 | `2026-06-02` |
| 类型 | 产品发布 / 平台能力扩展 |
| 核心变化 | 角色化插件、Sites、annotations，Codex 从开发工具扩到跨角色工作平台 |
| 关键信号 | Agent 的竞争焦点从代码生成转向工作流承接、工具接入和组织分发 |
| 与 `2026-07-05` 的关系 | 虽非当天发布，但它是截至 `7 月初` 仍最能解释行业走向的一条主线更新 |

## 重点进展全文中文翻译稿

以下为 OpenAI `2026-06-02` 文章 **《Codex for every role, tool, and workflow》** 的尽可能完整、忠实的中文翻译稿。保留原文主要结构、段落逻辑与条目层级；页面中的装饰性图片、图标墙与播放器控件不计入正文翻译。<sup><a href="#cite-1">[1]</a></sup>

### 标题与导语

**适用于每一种角色、工具与工作流的 Codex**

新的角色专用插件、Sites 与注释功能，帮助团队用 Codex 完成更多工作。

超过 `500 万` 人如今每周都在使用 Codex。Codex 最初是一个用于软件开发的工具，但它正越来越适用于更多种类的工作。非开发者，包括分析师、市场人员、运营人员、设计师、研究人员、投资者和银行家，约占全部 Codex 用户的 `20%`，而且其增长速度是开发者的 `3 倍以上`。

今天，OpenAI 推出几种让用户能用 Codex 完成更多工作的全新方式：可让 Codex 适配用户角色与所用工具的插件；帮助用户在原地细化结果的注释；以及一项预览能力，即创建交互式网站和应用，并通过 URL 与工作区共享。

在 OpenAI 内部，非技术团队使用 Codex 构建内部应用、准备高管材料、创建仪表盘，并把创意简报转化为符合品牌和设计约束的实际工作成果。在 Zapier，团队使用 Codex 从 Slack、Google Docs 与 Coda 等工具中提取知识，再把这些上下文转化为事故复盘、事故响应计划和功能工单。在 NVIDIA，研究人员正在使用 Codex 加快实验工作流，从寻找研究想法到为机器学习基础设施编写脚本。

### 让 Codex 按照团队的工作方式来工作

当 Codex 能够按照团队的工作方式来工作时，它最有用：连接到团队使用的工具，并随时准备产出团队所需的材料。

插件帮助 Codex 与团队已经在使用的工具、上下文和工作流协同工作。今天，OpenAI 推出 `6` 个新的角色专用插件，让 Codex 对更多类型的知识工作都变得有用，而且**不需要写代码**：

- 每个角色专用插件都把相关的应用、skills、指令和工作流打包在一起。合计包含 `62` 个常用应用和 `110` 个 skills。
- **数据分析插件** 帮助分析师和业务团队用数据回答问题。他们可以探索产品与业务数据，解释关键指标为何发生变化，并使用 Snowflake、Databricks Genie、Hex 和 Tableau 等工具创建报告与仪表盘，后续还会支持更多工具。
- **创意制作插件** 帮助市场和创意团队把一个 brief 转成可供评审的资产。团队可以创建 campaign board、制作并细化展示广告变体，并借助 Figma、Canva、Shutterstock、Picsart 与 Fal 等工具生成产品生活方式图片或适用于电商的图片集。
- **销售插件** 帮助销售团队把客户上下文带入推动交易前进的工作中。销售团队可以使用 Salesforce、HubSpot、Slack、Outreach、Clay、Rox 与 Actively 等工具，找到高优先级客户和信号、准备客户会议、完成会后跟进、更新客户记录、制定 close plan，并审查存在风险的交易。
- **产品设计插件** 面向把早期想法转成团队可评审的原型。团队可以探索产品方向、审计用户流程、基于实时 URL 做原型，并把静态截图变成交互式内容，且这些工作可以继续在 Figma 与 Canva 等工具中推进。
- **二级市场投资插件** 帮助投资者理解市场与公司信息。他们可以使用 Moody’s、Daloopa、Datasite、FactSet、LSEG、S&P、PitchBook 与 Hebbia 提供的信息，审阅财报、比较公司、跟踪信号，并评估某个投资逻辑是在增强还是减弱。
- **投资银行插件** 帮助银行家把研究和尽调结果转化为面向客户的材料。他们可以使用可信数据准备 pitch 材料、分析可比公司与交易，并把尽调结果转成建议。

插件开箱即用。团队也可以根据自己的工作流对其进行调整，或者为自己的系统和流程构建并分享自定义插件。

未来还会有更多角色专用插件，包括企业财务、私募股权投资、市场战略、战略咨询和法律。这还只是开始：OpenAI 正在朝着一个开放生态系统迈进，让合作伙伴可以直接在 Codex 和 ChatGPT 中创建并部署自己的插件。

### 用 Sites 分享工作成果

从现在开始，Codex 面向 Business 和 Enterprise 客户提供预览能力：创建并分享交互式、托管的网站和应用。

Sites 是一种面向想法的新型画布。Codex 可以把用户的想法、分析和计划转化为仪表盘、规划器、评审工作区、项目看板、画廊以及轻量工具。现在，Sites 可以通过 URL 与工作区中的任何人共享，为团队提供一个共同探索工作、贡献输入、跟踪进度并一起作出决策的空间。

例如，让 Codex 为即将到来的客户评审创建一个 site，它会生成一个交互式网页，其中包含该客户相关的产品更新、开放问题、使用趋势和下一步事项。也可以让它基于财务模型构建情景规划器，让管理层可以比较不同假设，而不是在文档标签页中来回阅读。还可以让它把发布材料转成一个活的中心枢纽，使团队能在其中找到最新信息、里程碑、负责人和决策。然后再要求 Codex 随着细节变化持续更新这个 site。

团队不再需要为了适应单一工具或单一文件的限制而改造工作，相反，他们可以创建适合工作本身的 sites。而且 sites 不是静态的。它们也可以帮助跟踪重大项目的进展、为客服代表提供指引，或充当团队创意简报的仓库。

OpenAI 也正在与包括 Vercel、Wix、Base44、Replit、Lovable、Figma、Webflow 和 Emergent 在内的早期合作伙伴合作，共同构建 sites 合作伙伴生态。

### 用 Annotations 细化工作成果

开发者已经在 Codex 中使用 annotations 来细化代码、Markdown 文件以及由 Codex 创建的网站。使用 annotations 时，用户可以指向自己想细化的精确部分，并告诉 Codex 需要改什么。现在，这种工作方式扩展到了用户创建的内容，例如文档、电子表格和幻灯片。

例如，选中 site 中的导航栏，让 Codex 更新字体。高亮投资逻辑中的某个论断，并要求 Codex 说明它来自哪里。标记幻灯片中的一张图表，并要求使用更清晰的标签。Codex 会把更新聚焦在用户选中的部分，这样用户就可以细化已有成果，而不必推倒重来，也不必重做那些已经满意的部分。Annotations 让 Codex 在“第一稿之后”变得更有用，因为那个阶段的工作真正需要判断、反馈和反复迭代。

### 可用性与开始使用

角色专用插件正在 Codex 的受支持地区逐步上线。用户可以从 Codex 插件目录中安装这些插件，Codex 也会帮助完成设置。Codex 还可以帮助用户自定义插件。对于 Business 和 Enterprise 工作区，管理员可以在工作区设置中控制底层应用权限。

Sites 正通过 Codex app 面向 Business 和 Enterprise 团队以预览形式逐步推出。Enterprise 管理员可以在管理设置中启用 Sites。

欢迎进一步了解团队如何使用 Codex，或与 OpenAI 团队联系以开始使用。

## 观察与后续跟踪

接下来最值得盯住的，不是“又多了一个 agent 产品”，而是以下几个验证点：

1. `role-specific plugins` 会不会演化成新的企业软件分发入口。
2. `Sites / interactive artifacts` 会不会把 agent 输出从“文件”升级成“协作表面”。
3. `MCP + skills + policy` 会不会成为所有主流 coding agent 的共同底座。
4. 企业是否会把 agent 从开发团队扩展到分析、销售、设计、运营等更广的知识工作岗位。

## Sources

<a id="cite-1"></a>[1] [官方] OpenAI, *Codex for every role, tool, and workflow*: OpenAI 将 Codex 从软件开发进一步扩展到跨角色、跨工具、跨工作流的平台，并推出 role-specific plugins、Sites 与 annotations。  
https://openai.com/index/codex-for-every-role-tool-workflow/

<a id="cite-2"></a>[2] [官方] OpenAI, *The Shift to Agentic AI: Evidence from Codex*: 基于 Codex 使用数据给出 agentic AI 扩散、并发、技能使用和任务复杂度提升的量化证据。  
https://cdn.openai.com/pdf/5d1e1489-21c0-43e4-9d42-f87efdbf0082/the-shift-to-agentic-ai-evidence-from-codex.pdf

<a id="cite-3"></a>[3] [官方] Google, *Introducing Managed Agents in the Gemini API*: Gemini API 开放托管式 agent，提供远程 Linux 环境、工具调用与 `AGENTS.md` / `SKILL.md` 定义方式。  
https://blog.google/innovation-and-ai/technology/developers-tools/managed-agents-gemini-api/

<a id="cite-4"></a>[4] [官方] Google, *Improve coding agents’ performance with Gemini API Docs MCP and Agent Skills*: Google 用 Docs MCP 与 Agent Skills 解决 coding agent 使用过期 API/SDK 的问题，并给出 eval 数据。  
https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-docsmcp-agent-skills/

<a id="cite-5"></a>[5] [官方] GitHub, *Schedule and automate tasks with Copilot cloud agent*: GitHub 为 Copilot cloud agent 引入定时和仓库事件触发自动化。  
https://github.blog/changelog/2026-06-02-schedule-and-automate-tasks-with-copilot-cloud-agent/

<a id="cite-6"></a>[6] [官方] GitHub, *Research, plan, and code with Copilot cloud agent*: GitHub 将 Copilot cloud agent 扩展到研究、规划和 branch 级执行。  
https://github.blog/changelog/2026-04-01-research-plan-and-code-with-copilot-cloud-agent/

<a id="cite-7"></a>[7] [官方] Cursor Changelog, *MCPs and Organizations in Team Marketplaces* 等更新：Team MCP 分发、组织级市场与团队治理能力增强。  
https://prod.cursor.com/changelog

<a id="cite-8"></a>[8] [官方] Cursor, *Build programmatic agents with the Cursor SDK*: Cursor 把桌面端/CLI/Web 的 agent 能力 SDK 化，推动编程 agent 从交互工具走向可编排基础设施。  
https://cursor.com/blog/typescript-sdk

<a id="cite-9"></a>[9] [官方] Anthropic, *Claude Code changelog*: Claude Code 持续增强子代理、背景任务、远程控制、模型治理与团队环境管理。  
https://docs.anthropic.com/en/release-notes/claude-code
