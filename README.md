# 职场汇报 HTML Skill

发一个链接、一份文档、几句话或几张图片，助手先确认汇报需求，给你一版预览，等你确认后再交付可下载的 HTML。**这是通用 Skill，不是工作台，不需要打开独立网站，也不默认发布到 Pages。**

## 三种内容处理方式

- **只改设计**：保留原文、数字和章节顺序，只改视觉。
- **帮我提炼**：可压缩、重组、突出决策；事实、数字口径和锁定内容不改。
- **原封不动转 HTML**：忠实转换文字、层级、表格、媒体和画板关系。

## 能帮你做什么

- **适配不同材料**：飞书、其他文档或 PDF、文字要点、截图和图片都可以混用。链接打不开，就用已提供的材料继续；只在必要时请你补可访问的文件、截图或文字。
- **只问有用的问题**：给谁看、希望听众理解或决定什么、哪些原文和数据必须保留。接着定内容、风格和配色，布局最后定；已明确的不再问。
- **先看，再改，再导出**：先给一版包含真实内容的预览，可以在预览里直接改字；本地 HTML 需要下载修改清单并发回原对话，不会自动同步。也可直接在对话说怎么改。内容或布局变了，重新确认当前稿，再交付离线可打开的单文件 HTML。不自动公开。
- **画板用网页原生图呈现**：有画板或流程截图时，把可读节点、连线、方向和图例重绘为 HTML/SVG。保留原意，不把整张截图贴上去，也不根据模糊图猜数据。

## 试着这样说

> 读这份飞书文档，按文档里的要求给负责人做一份 HTML 汇报。先给我看预览，确认后再导出。

> 这几句话是本周项目进展，这三张截图是界面变化。帮我确认还缺什么，做一份可打开的 HTML 汇报。

## 复制给 Agent 安装

把下面整段发给你的 Agent。它需要支持 Skills，并能写入你打算使用的环境。

```text
请帮我安装「职场汇报 HTML」Skill（work-report-html）：

https://github.com/ian370752-ai/work-report-studio/tree/main/skills/work-report-html

请先识别你当前运行在哪个 Agent 和哪个环境，再把整个 work-report-html 文件夹安装到这个 Agent 的用户级 Skill 目录，让我在不同项目中都能使用。保留 SKILL.md、references 和 assets 的目录结构，只安装这个 Skill，不需要创建网站或部署 GitHub Pages。

如果已有同名 Skill，请先确认是同一个项目，再询问我是否更新。安装后请验证 Agent 能发现 work-report-html，并告诉我怎么调用。如果当前环境不能安装，请说明卡在哪一步，不要报成已安装。
```

## 手动安装与设计参考

将 `skills/work-report-html/` 整个目录复制到支持 `SKILL.md` 的助手的技能目录，例如 Codex 项目的 `.agents/skills/`。然后在会话里用 `$work-report-html` 或直接说明汇报任务。也可让助手读取目录里的 [SKILL.md](skills/work-report-html/SKILL.md)。

[20 个中文设计参考](skills/work-report-html/references/design-patterns.md)涵盖飞书的首屏、Notion 的章节、即时设计的轻动效、墨刀的演示和 AntV 的图表。[通用画板重绘与验收](skills/work-report-html/references/whiteboards.md)覆盖流程图、思维导图、关系图及混合画板，并要求区分内容源和视觉参考，逐条核对原图节点和连线。风格不强制统一，蓝绿只是可选方案。


[验收量表与五个回归用例](skills/work-report-html/references/acceptance.md) · [预览改字与回传](skills/work-report-html/references/preview-editing.md)
