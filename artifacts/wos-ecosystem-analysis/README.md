# WOS 四主轴分析

当前交付：`index.html`，单文件，可直接离线打开。

2026-10-15 根据用户反馈重构：正文仅以经济、社交、渐进、商业化为四个核心部分，末尾作综合判断。去掉逐章四格与重复变量表，把术语解释放回游戏场景。

## 当前生成方式

```powershell
py -3 -X utf8 artifacts/wos-ecosystem-analysis/build_report_v2.py
py -3 -X utf8 artifacts/wos-ecosystem-analysis/check_report.py --static-only
```

- `build_report_v2.py` 是当前版本生成器。
- `build_report.py` 是初版研究生成器，仅作历史保留，不用于当前交付。
- `archive/index-v1.html` 保存重构前完整页面。
- `sources.json` 和 `evidence/` 沿用同次研究证据，不因重写而声称重新实机验证。
- `validation.json` 是当前静态结果；`browser-validation-v2.json` 是重构版浏览器结果。旧 `browser-validation.json` 对应第一版。

正文含 10 幅原创机制说明图、资源分配交互示例、3 张官方宣传图、27 个来源。前期阶段与情绪变化是明确标注的推演，尚缺连续实机证据。
