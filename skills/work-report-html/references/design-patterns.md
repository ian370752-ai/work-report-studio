# 设计参考与适用场景

不是复制网站，而是借一个解决具体问题的做法。参考链接并非运行时依赖。

| 风格 | 适合 | 建议 |
|---|---|---|
| 清爽产品 | 原型评审、权限与流程变更 | 先结论，再用界面或流程证明；可选天蓝＋青绿 |
| 极简高管 | 拍板、经营复盘、风险审议 | 短首屏、白底墨色、一个强调色；结论和待决策突出 |
| 深色数据 | 现场数据展示或大屏 | 深底高对比；常规连续阅读可优先用浅底 |
| 产品发布 | 能力展示、内部宣导 | 大一点的标题、一个主视觉和轻动效；少用装饰 |
| 编辑部/暖色 | 团队复盘、案例分享、调研报告 | 暖灰或沙色打底，编号与章节导语比卡片更重要 |

用户可以给自己的主色、辅助色、字体和明暗底。不要强制蓝绿、中文字体或任何一种布局。可借用这些色值作为起点：天蓝 #38BDF8、青绿 #14B8A6、墨色 #142844；淡紫 #6945A6；深海 #234D91；暖棕 #8A5338。浅色只作图形或底色，正文和按钮文字要检查对比；不靠颜色独自表达风险和状态。若选择 Manrope，只用于其覆盖字符，中文使用可用的中文字体回退。

## 网站导航

- 首屏和叙事：[飞书](https://www.feishu.cn/download)（克制的产品展示）、[Notion](https://www.notion.com/zh-cn)（一段一个重点）、[Apple](https://www.apple.com.cn/macbook-pro/)（一句重点配主视觉）、[HarmonyOS](https://www.harmonyos.com/)（按场景组织）、[小鹏](https://www.xiaopeng.com/)（场景分段）。
- 演示和排版：[墨刀](https://modao.cc/)（演示配讲解）、[即时设计](https://js.design/)（工作区组织和轻量入场思路）、[石墨文档](https://shimo.im/)（功能模块）、[Canva 可画](https://www.canva.cn/create/presentations/)（封面、分节和结尾）、[TAPD](https://www.tapd.cn/)（流程、里程碑）。
- 数据和流程：[AntV](https://antv.antgroup.com/)（关系与结构）、[ECharts](https://echarts.apache.org/zh/index.html)（趋势、对比、漏斗）、[FineBI](https://www.fanruan.com/finebi/)（指标与解释）、[DataV](https://www.aliyun.com/product/bigdata/datav)（远距可读性）、[ProcessOn](https://www.processon.com/)（分支和路径）、[Boardmix](https://boardmix.cn/)（画布总览）。
- 组件一致性：[Ant Design](https://ant.design/index-cn/)（表格和状态）、[Arco](https://arco.design/)（紧凑密度）、[Semi Design](https://semi.design/zh-CN/)（换色）、[TDesign](https://tdesign.tencent.com/)（跨端组件）。

适合动效时用首次入场上浮淡入，位移约 8–16 px、时长约 250–500 ms。不要让图上节点逐个延迟出现而破坏讲解顺序。响应 prefers-reduced-motion，预览可关闭，不依赖 JS 才能显示正文。
