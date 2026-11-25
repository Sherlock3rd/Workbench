# Experience Repetition Decay Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 在不改变橙色情绪曲线的前提下，用渐进期待和重复疲劳修正蓝色体验实际强度，并基于修正后分数重算整体趋势。

**Architecture:** 新建独立的 `experience_adjustment.py` 负责纯函数计算和参数读取，`analysis_model.py` 只负责严格契约校验，`viewer.js` 只消费已验证的 `effective_score`。三款基准游戏通过固定网格校准生成全局参数文件；参数锁定后再迁移 AOO/Beboo，并只构建本地盲测预览。

**Tech Stack:** Python 3 标准库、现有 `unittest`、JavaScript/Node VM 查看器测试、JSON 数据契约、现有静态 HTML 构建器。

## Global Constraints

- 情绪曲线、剧情高潮和心流高点判断完全不变。
- 原始 `experience.score` 逐点保持不变；它是即时体验基线。
- 蓝色体验线和趋势线都使用派生的 `effective_score`；橙色情绪线保持原算法。
- `effective_score = clamp(score + progression_bonus - repetition_penalty, 0, 5)`，按半入一位小数。
- 时间片开始时间 `<= 1200` 秒时重复惩罚恒为 0。
- 同类有效重复次数 `<= 5` 时重复惩罚恒为 0；第 6 次起才可能衰减。
- 普通奖励、结算、界面切换不恢复重复债务；`partial_break` 部分恢复，`full_break` 清空。
- 寒霜、三冰、Dark War 的趋势方向保持上升，新旧差值变化各自不得超过 `±0.2`。
- 参数对五款游戏共用；AOO/Beboo 不参与参数选择。
- AOO 趋势截止 28:58.5 `slg_entry`；Beboo 趋势覆盖完整录屏。
- 用户确认本地盲测结果前不得更新 GitHub Pages。

---

### Task 1: 纯函数体验修正引擎

**Files:**
- Create: `.cursor/skills/game-early-experience-breakdown/scripts/experience_adjustment.py`
- Create: `.cursor/skills/game-early-experience-breakdown/config/experience-model.json`
- Create: `.cursor/skills/game-early-experience-breakdown/tests/test_experience_adjustment.py`

**Interfaces:**
- Consumes: `global_curves.points[*]` 中的 `start`、`experience.score`、`progression_pull`、`repetition_context`。
- Produces: `ExperienceParameters`、`calculate_effective_experience(points, parameters)`、`expected_experience_fields(points, parameters)`、`load_locked_parameters()`。

- [ ] **Step 1: 写重复门槛、恢复和有效分的失败测试**

```python
def point(start, base=3.0, pull=0, family="combat", variation="reinforcement"):
    return {
        "start": start,
        "experience": {
            "score": base,
            "progression_pull": {"score": pull, "reason": "测试依据"},
            "repetition_context": {
                "loop_family_id": family,
                "variation": variation,
                "reason": "测试依据",
            },
        },
    }

def test_repetition_requires_time_and_count_thresholds():
    points = [point(start) for start in (0, 240, 480, 720, 960, 1200, 1260)]
    result = calculate_effective_experience(
        points,
        ExperienceParameters(0.6, 0.2, 1.2, 2),
    )
    assert [item["repetition_penalty"] for item in result[:6]] == [0, 0, 0, 0, 0, 0]
    assert result[6]["repetition_penalty"] == 0.4

def test_full_break_clears_and_partial_break_reduces_debt():
    points = [point(1500 + index * 60) for index in range(6)]
    points.append(point(1860, family="hero", variation="partial_break"))
    points.append(point(1920, family="combat"))
    points.append(point(1980, family="map", variation="full_break"))
    result = calculate_effective_experience(
        points,
        ExperienceParameters(0.6, 0.2, 1.2, 2),
    )
    assert result[5]["effective_repeat_count"] == 6
    assert result[7]["effective_repeat_count"] == 5
    assert result[8]["effective_repeat_count"] == 1

def test_progression_bonus_and_effective_score_use_half_up_rounding():
    result = calculate_effective_experience(
        [point(60, base=3.0, pull=4, family="", variation="full_break")],
        ExperienceParameters(0.6, 0.2, 1.2, 2),
    )[0]
    assert result == {
        "progression_bonus": 0.5,
        "repetition_penalty": 0.0,
        "effective_repeat_count": 0,
        "effective_score": 3.5,
    }
```

- [ ] **Step 2: 运行新测试并确认因模块缺失失败**

Run:

```powershell
py -3 -m unittest discover -s ".cursor/skills/game-early-experience-breakdown/tests" -p "test_experience_adjustment.py"
```

Expected: `ERROR`，包含 `ModuleNotFoundError: experience_adjustment`。

- [ ] **Step 3: 实现参数对象、固定舍入和债务状态机**

```python
@dataclass(frozen=True)
class ExperienceParameters:
    progression_weight: float
    penalty_step: float
    penalty_cap: float
    partial_recovery: int

def round_half_up_1(value: float) -> float:
    return math.floor(float(value) * 10 + 0.5) / 10

def calculate_effective_experience(points, parameters):
    debts = {}
    output = []
    for point in points:
        experience = point["experience"]
        context = experience["repetition_context"]
        family_id = context["loop_family_id"]
        if context["variation"] == "full_break":
            debts.clear()
        elif context["variation"] == "partial_break":
            debts = {
                key: max(0, value - parameters.partial_recovery)
                for key, value in debts.items()
            }
        if family_id:
            debts[family_id] = debts.get(family_id, 0) + 1
        repeat_count = debts.get(family_id, 0) if family_id else 0
        progression_bonus = round_half_up_1(
            parameters.progression_weight
            * float(experience["progression_pull"]["score"])
            / 5
        )
        penalty = 0.0
        if float(point["start"]) > 1200 and repeat_count > 5:
            penalty = round_half_up_1(min(
                parameters.penalty_cap,
                parameters.penalty_step * (repeat_count - 5),
            ))
        effective = round_half_up_1(min(
            5.0,
            max(0.0, float(experience["score"]) + progression_bonus - penalty),
        ))
        output.append({
            "progression_bonus": progression_bonus,
            "repetition_penalty": penalty,
            "effective_repeat_count": repeat_count,
            "effective_score": effective,
        })
    return output
```

`load_locked_parameters()` 从
`.cursor/skills/game-early-experience-breakdown/config/experience-model.json`
读取：

```json
{
  "version": "progression-repetition-v1",
  "parameters": {
    "progression_weight": 0.6,
    "penalty_step": 0.2,
    "penalty_cap": 1.2,
    "partial_recovery": 2
  }
}
```

- [ ] **Step 4: 运行新测试并确认通过**

Run: 与 Step 2 相同。

Expected: `Ran 3 tests ... OK`。

- [ ] **Step 5: 提交纯函数引擎**

```powershell
git add ".cursor/skills/game-early-experience-breakdown/scripts/experience_adjustment.py" ".cursor/skills/game-early-experience-breakdown/config/experience-model.json" ".cursor/skills/game-early-experience-breakdown/tests/test_experience_adjustment.py"
git commit -m "feat: add effective experience scoring engine"
```

### Task 2: 严格数据契约与迁移器

**Files:**
- Modify: `.cursor/skills/game-early-experience-breakdown/scripts/analysis_model.py:13-18,140-267,297-520,839-842`
- Create: `.cursor/skills/game-early-experience-breakdown/scripts/apply_experience_context.py`
- Modify: `.cursor/skills/game-early-experience-breakdown/tests/test_video_analysis_pipeline.py:131-160,287-380`

**Interfaces:**
- Consumes: Task 1 的 `load_locked_parameters()` 和 `expected_experience_fields()`。
- Produces: 严格验证后的 `global_curves.experience_model` 与逐点有效体验字段；CLI
  `apply_experience_context.py ANALYSIS CONTEXT --output OUTPUT`。

- [ ] **Step 1: 扩展测试夹具并写失败契约测试**

将 `valid_global_curves()` 的每个体验点扩展为以下输入字段：

```python
"experience": {
    "score": 3,
    "progression_pull": {"score": 2, "reason": "存在普通成长反馈"},
    "repetition_context": {
        "loop_family_id": "building_growth",
        "variation": "reinforcement",
        "reason": "继续基础建设循环",
    },
    "basis": {...},
    "summary": "体验投入程度稳定",
}
```

创建全部点后，测试夹具必须调用
`expected_experience_fields(points, load_locked_parameters())`，逐点写入
`effective_score` 和 `adjustments`，避免长视频夹具使用错误的固定重复次数。

新增断言：

```python
def test_experience_context_requires_existing_loop_family(self):
    data = valid_analysis()
    data["global_curves"]["points"][0]["experience"]["repetition_context"][
        "loop_family_id"
    ] = "missing"
    with self.assertRaisesRegex(
        analysis_model.AnalysisValidationError, "loop_family_id"
    ):
        analysis_model.validate_analysis(data)

def test_effective_score_must_match_derived_adjustments(self):
    data = valid_analysis()
    data["global_curves"]["points"][0]["experience"]["effective_score"] = 5
    with self.assertRaisesRegex(
        analysis_model.AnalysisValidationError, "effective_score|算法"
    ):
        analysis_model.validate_analysis(data)

def test_original_experience_score_is_not_rewritten(self):
    data = valid_analysis()
    original = [
        point["experience"]["score"]
        for point in data["global_curves"]["points"]
    ]
    migrated = apply_experience_context.apply_context(data, valid_context(data))
    self.assertEqual(
        original,
        [point["experience"]["score"] for point in migrated["global_curves"]["points"]],
    )
```

- [ ] **Step 2: 运行模型测试并确认新契约尚未生效**

Run:

```powershell
py -3 -m unittest discover -s ".cursor/skills/game-early-experience-breakdown/tests" -p "test_video_analysis_pipeline.py"
```

Expected: 至少 3 个新增测试失败，分别指向缺少 family 校验、派生值校验和迁移模块。

- [ ] **Step 3: 让 LOOP 校验返回 family 集合并在曲线校验中复算**

将 `_validate_global_loops(...)` 返回 `set[str]`，并调整调用顺序：

```python
family_ids = _validate_global_loops(root["global_loops"], slices, duration)
_validate_global_curves(root["global_curves"], slices, family_ids)
```

体验字段固定要求：

```python
_require_keys(
    experience,
    (
        "score", "progression_pull", "repetition_context",
        "effective_score", "adjustments", "basis", "summary",
    ),
    experience_location,
)
```

完成全部点的基本字段验证后，调用：

```python
expected = expected_experience_fields(points, load_locked_parameters())
```

逐点比较 `progression_bonus`、`repetition_penalty`、`effective_repeat_count`
和 `effective_score`；数字不匹配时抛出带点索引的 `AnalysisValidationError`。

- [ ] **Step 4: 实现原子迁移 CLI**

Context 文件固定为：

```json
{
  "points": [
    {
      "slice_index": 0,
      "progression_pull": {"score": 3, "reason": "近期解锁目标可见"},
      "repetition_context": {
        "loop_family_id": "building_growth",
        "variation": "full_break",
        "reason": "首次建立建设玩法层"
      }
    }
  ]
}
```

`apply_context()` 必须：

1. 要求索引从 0 连续覆盖全部时间片。
2. 深拷贝输入并保留每个原始 `experience.score`。
3. 写入上下文字段。
4. 调用 Task 1 算法写入派生字段。
5. 写入 `global_curves.experience_model` 的版本和锁定参数。
6. 调用 `analysis_model.validate_analysis()`。
7. 使用 `atomic_write_text()` 写输出。

- [ ] **Step 5: 运行模型测试并确认通过**

Run: 与 Step 2 相同。

Expected: 当前 `test_video_analysis_pipeline.py` 全部通过。

- [ ] **Step 6: 提交契约与迁移器**

```powershell
git add ".cursor/skills/game-early-experience-breakdown/scripts/analysis_model.py" ".cursor/skills/game-early-experience-breakdown/scripts/apply_experience_context.py" ".cursor/skills/game-early-experience-breakdown/tests/test_video_analysis_pipeline.py"
git commit -m "feat: validate effective experience context"
```

### Task 3: 查看器使用有效体验强度

**Files:**
- Modify: `.cursor/skills/game-early-experience-breakdown/assets/viewer.js:272-300,370-469,560-595`
- Modify: `.cursor/skills/game-early-experience-breakdown/assets/viewer.html`
- Modify: `.cursor/skills/game-early-experience-breakdown/tests/test_viewer_builder.py:650-740,1490-1550`

**Interfaces:**
- Consumes: Task 2 已验证的 `experience.effective_score` 和 `adjustments`。
- Produces: 蓝色体验线、阶段均值回归、Tooltip 和口径说明中的有效体验视图。

- [ ] **Step 1: 写查看器失败测试**

```python
def test_experience_line_and_trend_use_effective_score(self):
    data = valid_analysis(180)
    for index, point in enumerate(data["global_curves"]["points"]):
        point["experience"]["score"] = 4
        point["experience"]["effective_score"] = index + 1
    model = self.run_node(
        f"viewer.globalCurvesViewModel({json.dumps(data, ensure_ascii=False)})"
    )
    self.assertEqual(
        [1, 2, 3],
        [point["experienceScore"] for point in model["points"]],
    )
    self.assertEqual("rising", model["trendSummary"]["direction"])

def test_curve_tooltip_exposes_base_bonus_penalty_and_effective_score(self):
    script = (ROOT / "assets" / "viewer.js").read_text(encoding="utf-8")
    for phrase in ("原始即时分", "渐进期待", "重复疲劳", "有效体验"):
        self.assertIn(phrase, script)
```

- [ ] **Step 2: 运行查看器测试并确认仍读取 `score`**

Run:

```powershell
py -3 -m unittest discover -s ".cursor/skills/game-early-experience-breakdown/tests" -p "test_viewer_builder.py"
```

Expected: 新增测试失败，模型返回 `[4, 4, 4]`。

- [ ] **Step 3: 最小修改查看器数据流**

将阶段均值和点坐标统一改为：

```javascript
const effectiveExperienceScore = (point) =>
  Number(point.experience.effective_score);
```

`stageAverageExperienceObservations()`、`experienceScore` 和
`y.experience` 只能通过该函数读取。点模型额外暴露：

```javascript
experienceBaseScore: Number(point.experience.score),
progressionPull: { ...point.experience.progression_pull },
progressionBonus: Number(point.experience.adjustments.progression_bonus),
repetitionPenalty: Number(point.experience.adjustments.repetition_penalty),
effectiveRepeatCount: Number(
  point.experience.adjustments.effective_repeat_count
),
```

Tooltip 使用这些字段，不在浏览器端重算算法。

- [ ] **Step 4: 更新曲线说明**

`viewer.html` 的可折叠说明明确写出：

- 蓝色体验线为有效体验强度。
- 原始即时分保留在 Tooltip。
- 前 20 分钟或同类前 5 次不衰减。
- `partial_break/full_break` 的恢复语义。
- 趋势继续按阶段平均分等权回归。

- [ ] **Step 5: 运行查看器测试并确认通过**

Run: 与 Step 2 相同。

Expected: `test_viewer_builder.py` 全部通过。

- [ ] **Step 6: 提交查看器切换**

```powershell
git add ".cursor/skills/game-early-experience-breakdown/assets/viewer.js" ".cursor/skills/game-early-experience-breakdown/assets/viewer.html" ".cursor/skills/game-early-experience-breakdown/tests/test_viewer_builder.py"
git commit -m "feat: render effective experience scores"
```

### Task 4: 基准标注与全局参数校准

**Files:**
- Create: `.cursor/skills/game-early-experience-breakdown/scripts/calibrate_experience_model.py`
- Create: `.cursor/tmp/experience-curve-context/frost.json`
- Create: `.cursor/tmp/experience-curve-context/sanbing.json`
- Create: `.cursor/tmp/experience-curve-context/dark-war.json`
- Modify: `artifacts/early-experience/viewer/data/frost.json`
- Modify: `artifacts/early-experience/viewer/data/sanbing.json`
- Modify: `artifacts/early-experience/viewer/data/dark-war.json`
- Test: `.cursor/skills/game-early-experience-breakdown/tests/test_experience_adjustment.py`

**Interfaces:**
- Consumes: Task 1 的纯函数、Task 2 的 context 格式，以及三款基准数据。
- Produces: 锁定的 `config/experience-model.json` 和满足稳定性约束的三款迁移数据。

- [ ] **Step 1: 写固定网格和基准约束失败测试**

```python
def test_calibration_rejects_reference_delta_drift_over_point_two():
    with self.assertRaisesRegex(CalibrationError, "frost|0.2"):
        choose_parameters(
            candidates=[ExperienceParameters(0.8, 0.4, 1.6, 1)],
            references=[reference("frost", old_delta=1.176, new_delta=0.7)],
        )

def test_calibration_never_reads_blind_datasets():
    selected = choose_parameters(
        candidates=[ExperienceParameters(0.6, 0.2, 1.2, 2)],
        references=valid_reference_triplet(),
    )
    self.assertNotIn("aoo", selected.reference_names)
    self.assertNotIn("beboo", selected.reference_names)
```

- [ ] **Step 2: 运行测试并确认校准模块缺失**

Run:

```powershell
py -3 -m unittest discover -s ".cursor/skills/game-early-experience-breakdown/tests" -p "test_experience_adjustment.py"
```

Expected: `ImportError` 或 `NameError` 指向 `calibrate_experience_model`。

- [ ] **Step 3: 实现固定参数网格与损失函数**

网格必须严格为：

```python
progression_weights = (0.4, 0.5, 0.6, 0.7, 0.8)
penalty_steps = (0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4)
penalty_caps = (0.8, 1.0, 1.2, 1.4, 1.6)
partial_recoveries = (1, 2, 3)
```

每个候选先计算三款阶段等权趋势；任一方向不为 `rising` 或
`abs(new_delta - old_delta) > 0.2` 立即淘汰。剩余候选按设计规格损失函数排序。

- [ ] **Step 4: 逐片标注三款基准 context**

每个 context 必须连续覆盖全部时间片。标注时逐片读取：

- 七维 `fact`，尤其是渐进、地图和核心循环。
- `global_loops` 中关联的 `loop_family_id`。
- 该片主图/证据图和已有体验依据。

硬规则：

- 普通奖励最高 `progression_pull=2`。
- 明确近期解锁或新挑战可为 3。
- 新系统/地图且继续展示下一目标可为 4。
- 重大玩法层并扩大选择空间才可为 5。
- 首次新玩法层使用 `full_break`。
- 不改变核心行为的再次建设、战斗或养成使用 `reinforcement`。
- 新核心行为但未形成新玩法层使用 `partial_break`。

使用 Task 2 CLI 分别生成临时迁移结果；在参数锁定前不得覆盖正式数据。

- [ ] **Step 5: 运行校准并写入全局参数文件**

Run:

```powershell
py -3 ".cursor/skills/game-early-experience-breakdown/scripts/calibrate_experience_model.py" `
  --reference "frost=artifacts/early-experience/viewer/data/frost.json,.cursor/tmp/experience-curve-context/frost.json,1.176" `
  --reference "sanbing=artifacts/early-experience/viewer/data/sanbing.json,.cursor/tmp/experience-curve-context/sanbing.json,1.347" `
  --reference "dark-war=artifacts/early-experience/viewer/data/dark-war.json,.cursor/tmp/experience-curve-context/dark-war.json,1.464" `
  --output ".cursor/skills/game-early-experience-breakdown/config/experience-model.json"
```

Expected JSON:

```json
{
  "status": "locked",
  "reference_names": ["frost", "sanbing", "dark-war"],
  "constraints_passed": true
}
```

输出还必须包含选中参数和三款新旧 delta。

- [ ] **Step 6: 用锁定参数迁移三款正式数据并复验**

对三款分别运行 `apply_experience_context.py`，输出回各自工作区 `analysis.json`，再用
`build_viewer.py --dataset-id <id>` 更新统一本地 viewer。执行断言：

```python
assert all(result["direction"] == "rising" for result in references)
assert all(abs(result["new_delta"] - result["old_delta"]) <= 0.2 for result in references)
assert all(result["base_scores_unchanged"] for result in references)
```

- [ ] **Step 7: 运行完整测试**

Run:

```powershell
py -3 -m unittest discover -s ".cursor/skills/game-early-experience-breakdown/tests"
```

Expected: 全部通过；只允许现有明确 skip。

- [ ] **Step 8: 提交校准器、锁定参数与三款基准数据**

```powershell
git add ".cursor/skills/game-early-experience-breakdown/scripts/calibrate_experience_model.py" ".cursor/skills/game-early-experience-breakdown/config/experience-model.json" "artifacts/early-experience/viewer/data/frost.json" "artifacts/early-experience/viewer/data/sanbing.json" "artifacts/early-experience/viewer/data/dark-war.json"
git commit -m "feat: calibrate effective experience model"
```

临时 context 文件不提交。

### Task 5: AOO/Beboo 盲测与本地对比

**Files:**
- Create: `.cursor/tmp/experience-curve-context/aoo.json`
- Create: `.cursor/tmp/experience-curve-context/beboo.json`
- Modify: `artifacts/early-experience/viewer/data/aoo.json`
- Modify: `artifacts/early-experience/viewer/data/beboo.json`
- Modify: `artifacts/early-experience/viewer/index.html`
- Modify: `session/requirements/game-early-experience-breakdown.md`
- Modify: `session/session.md`

**Interfaces:**
- Consumes: Task 4 已锁定的全局参数；不得再次调用校准器选择参数。
- Produces: AOO/Beboo 本地盲测 viewer 和五款新旧趋势对比摘要。

- [ ] **Step 1: 记录参数锁定证明**

执行并保存当前参数文件 SHA-256：

```powershell
py -3 -c "import hashlib,pathlib; p=pathlib.Path(r'.cursor/skills/game-early-experience-breakdown/config/experience-model.json'); print(hashlib.sha256(p.read_bytes()).hexdigest())"
```

在迁移前后再次计算，两个哈希必须完全一致。

- [ ] **Step 2: 逐片标注 AOO/Beboo context**

使用与 Task 4 完全相同的评分规则。额外约束：

- AOO 不因预期结果为上升而提高分数；每个 4/5 分必须引用实际新系统、地图或后续目标。
- Beboo 不因预期结果为下降而降低分数；重复衰减只由 family、variation、时间和次数派生。
- Beboo 的普通奖励、捕捉结算、拍照、卡牌翻转和界面切换不得标为新玩法层。
- AOO 28:58.5 `slg_entry` 后的片不参与趋势，但仍生成有效体验分。

- [ ] **Step 3: 使用锁定参数迁移两款数据**

分别运行 `apply_experience_context.py`，再运行 `analysis_model.py`。任何缺失理由、family 引用错误或
派生值不一致都必须停止，不允许填默认值继续。

- [ ] **Step 4: 构建本地 viewer，不发布 Pages**

```powershell
py -3 ".cursor/skills/game-early-experience-breakdown/scripts/build_viewer.py" "artifacts/early-experience/work/aoo/analysis.json" --output-dir "artifacts/early-experience/viewer" --dataset-id aoo --dataset-name AOO
py -3 ".cursor/skills/game-early-experience-breakdown/scripts/build_viewer.py" "artifacts/early-experience/work/beboo/analysis.json" --output-dir "artifacts/early-experience/viewer" --dataset-id beboo --dataset-name Beboo
```

- [ ] **Step 5: 输出五款对比摘要**

控制台 JSON 固定包含顶层 `parameters_sha256_unchanged`，以及 `games` 下五款游戏各自的
`old_delta`、真实 `new_delta`、真实 `direction` 和 `base_scores_unchanged`；不得为 AOO/Beboo
预设方向或目标值。另输出逐片
`base_score/progression_bonus/repetition_penalty/effective_score`，供用户检查差异来源。

- [ ] **Step 6: 更新需求记录但不声称发布**

记录：

- 锁定参数与基准约束结果。
- AOO/Beboo 的真实盲测 delta。
- 本地 viewer 路径。
- Pages 尚未更新，等待用户确认。

- [ ] **Step 7: 运行完整验证**

```powershell
py -3 -m unittest discover -s ".cursor/skills/game-early-experience-breakdown/tests"
```

Expected: 全部通过；只允许现有明确 skip。随后用脚本断言五款情绪数组与迁移前完全一致。

- [ ] **Step 8: 向用户提交本地结果，不提交 Pages**

报告五款新旧趋势、AOO/Beboo 关键变化片和本地查看方式。等待用户明确确认后，另行执行 viewer
数据提交与 GitHub Pages 发布。

## Self-Review Results

- Spec coverage: 数据契约、公式、门槛、恢复、基准校准、盲测、查看器、错误处理和发布门禁均有对应任务。
- Placeholder scan: 无 `TBD/TODO/implement later`，盲测输出只定义字段，不预填目标结果。
- Type consistency: `ExperienceParameters`、`calculate_effective_experience()`、`expected_experience_fields()`、`load_locked_parameters()` 在 Task 1 定义，后续调用名称一致。
- Scope: 单一子系统为“体验有效分及其趋势”；飞书结构和 Pages 发布不在本计划执行范围内。
