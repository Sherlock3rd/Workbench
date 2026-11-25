# Remove Viewer Filter Bar Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 彻底移除统一前期体验查看器顶部“阶段 / 关键节点 / 重置筛选”栏，同时保留全部导航和图表交互。

**Architecture:** 删除筛选栏结构、样式和事件依赖；查看器初始化时直接将所有时间片设为可见。阶段快速跳转、曲线显隐、LOOP 图例和数据集切换继续使用现有独立逻辑。

**Tech Stack:** HTML、CSS、原生 JavaScript、Python `unittest`

## Global Constraints

- 只删除顶部时间片筛选栏。
- 保留阶段快速跳转、曲线显隐按钮、LOOP 图例和数据集切换。
- 不改变时间片、曲线、LOOP 或分析数据。
- 重建并推送 GitHub Pages。

---

### Task 1: 删除顶部筛选栏及运行时依赖

**Files:**
- Modify: `.cursor/skills/game-early-experience-breakdown/tests/test_viewer_builder.py`
- Modify: `.cursor/skills/game-early-experience-breakdown/assets/viewer.html`
- Modify: `.cursor/skills/game-early-experience-breakdown/assets/viewer.css`
- Modify: `.cursor/skills/game-early-experience-breakdown/assets/viewer.js`
- Modify: `.cursor/skills/game-early-experience-breakdown/SKILL.md`
- Modify: `.cursor/skills/game-early-experience-breakdown/reference.md`
- Modify: `session/requirements/game-early-experience-breakdown.md`
- Rebuild: `artifacts/early-experience/viewer/index.html`

**Interfaces:**
- Consumes: `data.slices`、现有 `state.visible` 布尔数组。
- Produces: 无筛选控件的查看器；初始化后 `state.visible` 全部为 `true`。

- [ ] **Step 1: 写入失败测试**

在 `test_viewer_builder.py` 中将筛选栏测试改为：

```python
def test_shared_viewer_omits_top_filter_bar(self):
    html = (ROOT / "assets" / "viewer.html").read_text(encoding="utf-8")
    script = (ROOT / "assets" / "viewer.js").read_text(encoding="utf-8")
    css = (ROOT / "assets" / "viewer.css").read_text(encoding="utf-8")
    combined = html + script + css
    for removed in (
        'id="filters"',
        'id="stage-filter"',
        'id="highlight-filter"',
        'id="reset-filters"',
        "applyFilters",
        "matchesSlice",
        "replaceSelectOptions",
        ".filters",
    ):
        self.assertNotIn(removed, combined)
    self.assertIn('id="stage-summary"', html)
    self.assertIn('id="emotion-curve-legend"', html)
    self.assertIn('id="global-loop-legend"', html)
```

- [ ] **Step 2: 运行测试并确认失败**

Run:

```powershell
py -3 -m unittest discover -s ".cursor/skills/game-early-experience-breakdown/tests" -p "test_viewer_builder.py" -k omits_top_filter_bar
```

Expected: FAIL，因为模板仍包含 `id="filters"`。

- [ ] **Step 3: 最小化删除筛选实现**

删除 `viewer.html` 的 `#filters` section；删除 `viewer.css` 的 `.filters` 规则及移动端覆盖；删除
`viewer.js` 的 `matchesSlice`、`replaceSelectOptions`、`applyFilters`、相关导出及三个筛选控件监听。
同步删除只验证这些函数的旧单元测试。把初始化调用：

```javascript
applyFilters();
```

替换为：

```javascript
state.visible = data.slices.map(() => true);
byId("result-count").textContent = `${data.slices.length} 个时间片`;
renderSelected();
renderGlobalLoops();
```

- [ ] **Step 4: 更新文档口径**

将 Skill、reference 和需求账本中的“保留阶段、关键节点和重置筛选”改为“页面不提供顶部时间片筛选；
阶段快速跳转、曲线显隐和 LOOP 图例保留”。

- [ ] **Step 5: 运行完整验证**

Run:

```powershell
py -3 -m unittest discover -s ".cursor/skills/game-early-experience-breakdown/tests"
node --check ".cursor/skills/game-early-experience-breakdown/assets/viewer.js"
```

Expected: 全部测试通过，JavaScript 语法检查退出码为 0。

- [ ] **Step 6: 重建并部署 Pages**

使用 `build_viewer._render_index("data/frost.json")` 重建
`artifacts/early-experience/viewer/index.html`，仅将根 `index.html` 推送到
`Sherlock3rd/early_stage`，等待 `pages-build-deployment` 成功。
