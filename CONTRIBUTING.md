# 贡献与维护说明

样例用同一份虚构材料。添加风格后，在同一个提交里更新风格清单、示例实现和生成文件：

- 基础风格登记在 `examples/themes.json`；扩展风格登记在 `skills/work-report-html/references/spacedesign-presets.json`，并在 `examples/spacedesign.template.html` 中提供同 ID 的样例。每个样例还需要在 `examples/categories.json` 中归入一个大类；原样例链接不因分类而改变。
- 运行下面第一条命令，从同一份清单重新生成画廊、根 README 和样例 README。不要手改生成的风格目录。

```bash
python scripts/build_report_examples.py
python -m pip install playwright==1.56.0
python -m playwright install chromium
python scripts/capture_report_examples.py
```

`python scripts/build_report_examples.py --check` 用于确认风格名称、数量和链接已同步；GitHub Actions 同样运行此检查，遗漏生成文件会报错。浏览器脚本用于验收样例，以及生成基础样例截图。Pages 只从 `main /docs` 发布虚构样例。
