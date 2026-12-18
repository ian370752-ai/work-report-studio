# 职场汇报 HTML Skill

**把飞书文档、几句要点、截图或画板，做成一份可以离线打开的中文汇报。** 先用你的真实内容看三套方向，选定后再做完整稿。不需要打开工作台，也不会自动公开。

[在线试玩样例](https://ian370752-ai.github.io/work-report-studio/) · [安装](#快速安装) · [看三个案例](#三个汇报案例) · [全部风格](#样例画廊)

## 能帮你做什么

- **把关键信息放到听众最先看的地方。** 给负责人看就先讲要拍板什么；做数据复盘就先亮结果，再交代数据口径和边界。原文不能动，也可以只改设计。
- **不用靠“高级一点”来猜风格。** 确认听众、内容边界、字体和信息密度后，默认给三套可打开的预览。三套用同一份真实标题、正文和图表，换的是结构和阅读重点，不只是颜色。
- **把飞书画板变成网页里的流程图。** 用原生 HTML/SVG 重绘可读节点、分支和回流，核对连线方向；不贴整张截图，不猜看不清的内容。
- **选中后还能改字，最后拿到一个 HTML。** 核对实际打开的文件、字体、配色和动效，附简短验收记录。默认不发布，也不改源文档。

## 快速安装

适用于支持 Skills 的 Codex 或其他 Agent。复制整段，不需要部署网站。

```text
请帮我安装「职场汇报 HTML」Skill（work-report-html）：

https://github.com/ian370752-ai/work-report-studio/tree/main/skills/work-report-html

请先识别你当前运行在哪个 Agent 和哪个环境，再把整个 work-report-html 文件夹安装到这个 Agent 的用户级 Skill 目录，让我在不同项目中都能使用。保留 SKILL.md、references 和随附资源的目录结构，只安装这个 Skill，不需要创建网站或部署 GitHub Pages。

如果已有同名 Skill，请先确认是同一个项目，再询问我是否更新。安装后请验证 Agent 能发现 work-report-html，并告诉我怎么调用。如果当前环境不能安装，请说明卡在哪一步，不要报成已安装。
```

安装后可以说：**「用 `$work-report-html` 读这份飞书文档，汇报给运营负责人。原文和数字不要动，先给我看三套预览。」**

## 三个汇报案例

下面用的是**同一份虚构采购试点材料**，便于对比不同的阅读方式，不是真实经营案例。

| 产品评审 · 澄蓝协作 | 数据复盘 · 钴蓝刻度 | 流程交接 · 松墨长读 |
| :--- | :--- | :--- |
| [![澄蓝协作：首屏决策](examples/blue-teal/cover.png)](https://ian370752-ai.github.io/work-report-studio/#blue-teal) | [![钴蓝刻度：数据证据](examples/cobalt/evidence.png)](https://ian370752-ai.github.io/work-report-studio/#cobalt) | [![松墨长读：执行流程](examples/forest/workflow.png)](https://ian370752-ai.github.io/work-report-studio/#forest) |
| **先让负责人拍板。** 首屏先交代「扩围，不全量」，再引导看依据和流程。 | **让数字和口径一起出现。** 指标、趋势和统计范围放在同一节，不把前后变化说成因果。 | **让接手的人沿着规则走。** 原生流程图把自动分派、人工补证和回到校验画清楚。 |
| [打开案例 ↗](https://ian370752-ai.github.io/work-report-studio/#blue-teal) | [打开案例 ↗](https://ian370752-ai.github.io/work-report-studio/#cobalt) | [打开案例 ↗](https://ian370752-ai.github.io/work-report-studio/#forest) |

<!-- report-gallery:start -->
## 样例画廊

[在线查看全部样例：左侧搜索与切换](https://ian370752-ai.github.io/work-report-studio/)

**6 大类、29 套风格。** 在线预览可跨类搜索、修改风格提示词并下载当前 HTML。
[字体样本馆](https://ian370752-ai.github.io/work-report-studio/#typography/zh)：中文标题和正文独立选字，支持按简称、字名和场景搜索；搭配英文和数字后可复制 CSS。
[布局参考](https://ian370752-ai.github.io/work-report-studio/#layouts/all)：查看不同页面结构、适用场景和不建议使用的情况。
[配色实验室](https://ian370752-ai.github.io/work-report-studio/#colors/all)：试配、自定义颜色并检查文字对比度。
[图标与组件库](https://ian370752-ai.github.io/work-report-studio/#components/all)：浏览、预览并复制常用汇报图标、组件和图表。

| 一级分类 | 样例 | 适用场景 | 设计特点 |
|:--|:--|:--|:--|
| 轻盈产品 | [澄蓝协作](https://ian370752-ai.github.io/work-report-studio/#blue-teal) | 产品方案、跨团队项目进展 | 天蓝与青绿分工，左侧目录配轻卡片。 |
| 轻盈产品 | [天蓝交付](https://ian370752-ai.github.io/work-report-studio/#feishu-download) | 项目收尾、材料总览、文档入口 | 居中结论、胶囊导航和五张大图标入口卡，按决策、证据和交付分区。 |
| 轻盈产品 | [暖白拼页](https://ian370752-ai.github.io/work-report-studio/#notion) | 团队周报、协作进展、行动同步 | 暖灰底和模块白卡，摘要和任务可切换。 |
| 轻盈产品 | [青蓝任务笺](https://ian370752-ai.github.io/work-report-studio/#workbuddy) | 周报、协作进展、下一步行动 | 淡青蓝底，按目标、观察、待决策组织任务。 |
| 轻盈产品 | [晴空分色](https://ian370752-ai.github.io/work-report-studio/#rain) | 章节多的技术方案、长文档汇报 | 冷白底，彩色标签区分章节，可拖动周次查看走势。 |
| 数据决策 | [钴蓝刻度](https://ian370752-ai.github.io/work-report-studio/#cobalt) | 经营复盘、增长实验、指标对照 | 钴蓝网格、紧凑大数字和高对比趋势图。 |
| 数据决策 | [暖纸旁证](https://ian370752-ai.github.io/work-report-studio/#flint) | 管理层决策、结论需要追溯的报告 | 暖白三栏、墨蓝结论与可联动的橙色证据。 |
| 数据决策 | [静蓝求证](https://ian370752-ai.github.io/work-report-studio/#quiet-blue) | 研究结论、方案答疑、证据型决策 | 极简蓝白首屏，中央提问，下方展开结论、依据与待验证项。 |
| 数据决策 | [靛幕速览](https://ian370752-ai.github.io/work-report-studio/#indigo) | 管理层速读、效率项目复盘 | 靛紫封面配白色摘要卡，可键盘切换决策、指标、风险。 |
| 数据决策 | [云带白瓷](https://ian370752-ai.github.io/work-report-studio/#ribbon) | 跨团队业务方案、平台能力与核心指标 | 斜向彩带只点缀封面，白卡集中呈现数字。 |
| 纸感研究 | [松墨长读](https://ian370752-ai.github.io/work-report-studio/#forest) | 深度调研、季度回顾 | 深松绿封面、暖纸正文和细线分章。 |
| 纸感研究 | [陶墨札记](https://ian370752-ai.github.io/work-report-studio/#claude) | 研究简报、风险研判、方案预审 | 米白与暖陶红，宋体标题配可展开的结论卡。 |
| 纸感研究 | [亚麻图版](https://ian370752-ai.github.io/work-report-studio/#aesop) | 策略研究、运营观察、方法汇报 | 亚麻白配炭棕，短结论与研究图版左右对照。 |
| 纸感研究 | [橡木索引](https://ian370752-ai.github.io/work-report-studio/#catalog) | 项目归档、系列复盘、知识沉淀 | 深绿阅览区、牛皮纸卡与可搜索抽屉。 |
| 纸感研究 | [金签刊页](https://ian370752-ai.github.io/work-report-studio/#monocle) | 业务月报、行业观察、重点专题 | 报刊黄横条、宋体刊头和竖线分栏。 |
| 工程技术 | [白格构图](https://ian370752-ai.github.io/work-report-studio/#vercel) | 架构评审、工程实施路径 | 细线黑白网格，以模块分开输入、验证和输出。 |
| 工程技术 | [石墨工程录](https://ian370752-ai.github.io/work-report-studio/#codex) | 研发进度、功能交付、阶段验收 | 黑白主版和等宽清单，按需求、实现、验收呈现。 |
| 工程技术 | [点阵红印](https://ian370752-ai.github.io/work-report-studio/#nothing) | 功能发布、产品规格、版本速览 | 浅灰点阵和等宽字，信号红只标关键状态。 |
| 工程技术 | [暖砂变更簿](https://ian370752-ai.github.io/work-report-studio/#claude-code) | 技术变更、发布纪要、验收记录 | 暖砂封面搭深色记录窗，陶橙只点亮待关注项。 |
| 工程技术 | [深蓝微光](https://ian370752-ai.github.io/work-report-studio/#night) | 研发成果、上线历程、技术复盘 | 深海蓝衬荧光绿状态，节点串起处理路径。 |
| 工程技术 | [玄黑信号](https://ian370752-ai.github.io/work-report-studio/#resend) | 上线监控、接口变更、运行状态复盘 | 黑色画布、银白标题，翡翠绿只用于状态。 |
| 战略全景 | [群青全景](https://ian370752-ai.github.io/work-report-studio/#ultramarine) | 年度战略、组织成果、多业务线总览 | 宽屏群青封面先讲方向，三张分区卡让读者直达战略、成果和执行。 |
| 战略全景 | [橙脉矩阵](https://ian370752-ai.github.io/work-report-studio/#orange-matrix) | 集团战略、业务版图、跨团队协同复盘 | 暖橙点题的战略首屏，分组矩阵和三段里程碑区分经营结果、流程保障、下一步。 |
| 战略全景 | [银灰标尺](https://ian370752-ai.github.io/work-report-studio/#polestar) | 性能指标、里程碑、阶段目标 | 冷灰直角、大号细字数字，以细线辅助对照。 |
| 战略全景 | [银纹行记](https://ian370752-ai.github.io/work-report-studio/#rimowa) | 项目全景、阶段交付、年度成果 | 银白竖槽、宽字距编号，把交付读成一段旅程。 |
| 创意叙事 | [象牙画册](https://ian370752-ai.github.io/work-report-studio/#maison) | 方案对比、改版前后、成果展陈 | 象牙白大字排版，蓝色对照尺切换基线与结果。 |
| 创意叙事 | [黑幕分镜](https://ian370752-ai.github.io/work-report-studio/#a24) | 项目故事、代表案例、成果展映 | 宽画幅深色封面、直角排版和章节式叙事。 |
| 创意叙事 | [黑字留影](https://ian370752-ai.github.io/work-report-studio/#trail) | 项目作品集、代表性案例开场 | 黑白粗体居中，指针只在封面带出证据卡。 |
| 创意叙事 | [橙线巨字](https://ian370752-ai.github.io/work-report-studio/#kinetic) | 提案开场、战略观点、发布宣言 | 暖白实字、英文描边和单一信号橙。 |

<details>
<summary>展开基础样例的预览截图和源码</summary>

### 澄蓝协作

天蓝与青绿分工，左侧目录配轻卡片。

| 封面与决策 | 数据与正文 | 执行流程 |
|:--:|:--:|:--:|
| [![封面](examples/blue-teal/cover.png)](examples/blue-teal/cover.png) | [![数据](examples/blue-teal/evidence.png)](examples/blue-teal/evidence.png) | [![流程](examples/blue-teal/workflow.png)](examples/blue-teal/workflow.png) |

[查看 HTML 源文件](examples/blue-teal/report.html) · [下载 HTML（保存后用浏览器打开）](https://raw.githubusercontent.com/ian370752-ai/work-report-studio/main/examples/blue-teal/report.html)

### 钴蓝刻度

钴蓝网格、紧凑大数字和高对比趋势图。

| 封面与决策 | 数据与正文 | 执行流程 |
|:--:|:--:|:--:|
| [![封面](examples/cobalt/cover.png)](examples/cobalt/cover.png) | [![数据](examples/cobalt/evidence.png)](examples/cobalt/evidence.png) | [![流程](examples/cobalt/workflow.png)](examples/cobalt/workflow.png) |

[查看 HTML 源文件](examples/cobalt/report.html) · [下载 HTML（保存后用浏览器打开）](https://raw.githubusercontent.com/ian370752-ai/work-report-studio/main/examples/cobalt/report.html)

### 松墨长读

深松绿封面、暖纸正文和细线分章。

| 封面与决策 | 数据与正文 | 执行流程 |
|:--:|:--:|:--:|
| [![封面](examples/forest/cover.png)](examples/forest/cover.png) | [![数据](examples/forest/evidence.png)](examples/forest/evidence.png) | [![流程](examples/forest/workflow.png)](examples/forest/workflow.png) |

[查看 HTML 源文件](examples/forest/report.html) · [下载 HTML（保存后用浏览器打开）](https://raw.githubusercontent.com/ian370752-ai/work-report-studio/main/examples/forest/report.html)

</details>
<!-- report-gallery:end -->

## 内容能改多少？

| 模式 | 可以做什么 |
| :--- | :--- |
| **只改设计** | 保留原文、数字和章节顺序，调整视觉与布局。 |
| **帮我提炼** | 压缩和重组内容，把结论与待决策项提前；事实、数字口径和锁定内容不改。 |
| **原封不动转 HTML** | 忠实转换文字、层级、表格、媒体和画板关系。 |

[交付验收清单](skills/work-report-html/references/acceptance.md) · [飞书画板重绘](skills/work-report-html/references/whiteboards.md) · [预览改字与回传](skills/work-report-html/references/preview-editing.md) · [技能入口](skills/work-report-html/SKILL.md)

手动安装：复制整个 `skills/work-report-html/` 到 Agent 的技能目录；只想在当前 Codex 项目启用，也可放进项目的 `.agents/skills/`。

> 本地 HTML 不会自动把编辑同步回对话。可以回传修改清单，或直接在对话里说清改动。
