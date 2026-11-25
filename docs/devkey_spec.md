# Dobe 语言包 Devkey 规范

> 来源：飞书文档 `https://lilithgames.feishu.cn/docx/Elkbd7WKyoW4ZYxdYeLc1T1jnbe`  
> 文档版本：revision `1229`  
> 适用目的：
> 1. 研发和本地化可依据本文档创建正确的键值。
> 2. 研发和本地化可依据本文档检查键值或文本是否符合规范。

## 1. Devkey 定义与用途

Devkey 是研发用于识别和定位词条的唯一值，用于定位词条在策划表内所处位置，帮助译者确定词条的语境信息，是翻译过程中最重要的参考信息。

Devkey 的用途：

- 方便研发和本地化双方进行词条管理。
- 规范且完整的 Devkey 能减少研发和本地化管理成本。
- 规范 Devkey 有助于提升译者翻译质量。
- 规范 Devkey 是后续高效、顺利本地化流程的基础。
- 规范 Devkey 便于语言包管理，也便于进行词条备注自动化。

## 2. 键值书写规范

### 2.1 标准格式

基础格式：

```text
LC_<TAB>_<模块>_<编号或代号>_<文本类型>
```

字段含义：

| 字段 | 含义 | 要求 |
|---|---|---|
| `LC` | 语言包键值前缀 | 固定前缀 |
| `<TAB>` | TAB 名称 | 对应一级功能模块 |
| `<模块>` | 模块名称 | 对应二级功能 |
| `<编号或代号>` | 索引 | 对应词条在策划表内的具体索引，通常是数字或单词 |
| `<文本类型>` | 文本功能 | 对应词条的具体文本功能，如名称、描述、按钮、提示等 |

带变体的扩展格式：

```text
LC_<TAB>_<模块>_<编号或代号>_<文本类型>_<变体>
```

常见变体包括：

| 变体 | 含义 | 适用场景 |
|---|---|---|
| `SING` | 单数 | 单复数需要拆分时的单数词条 |
| `PL` | 复数 | 单复数需要拆分时的复数词条 |
| `FEMALE` | 女性主角/女性语境 | 剧情或玩家相关文本存在性别影响 |
| `MALE` | 男性主角/男性语境 | 剧情或玩家相关文本存在性别影响 |
| `MOBILE` | 移动端 | 同中文在移动端和 PC 端翻译不同 |
| `PC` | PC 端 | 同中文在移动端和 PC 端翻译不同 |

> 注：项目可以根据实际需求维护更多变体。若某类剧情文本项目内约定不显式写文本类型，也必须保证同一模块内写法一致，并能清楚表达语境。

### 2.2 创建 Devkey 的步骤

1. 确定词条所属一级功能，选择或新增 `<TAB>`。
2. 确定词条所属二级功能，选择或新增 `<模块>`。
3. 填写能稳定定位策划表位置的 `<编号或代号>`。
4. 根据词条功能选择 `<文本类型>`。
5. 判断是否需要拆分 Devkey；如需要，在末尾追加清晰的变体后缀。
6. 检查同一项目内 TAB、模块、文本类型、变体写法是否统一。

## 3. TAB 与一级功能映射关系

以下为示例，后续需要本地化和研发根据项目开发进程持续维护。

| TAB 名称 | 中文含义 | 说明 |
|---|---|---|
| `COMMON` | 常用文本 | 跨功能模块公共词条表内词条会在多个游戏场景内复用 |
| `ALLIANCE` | 联盟 | 联盟相关功能词条，含联盟管理、集结、领土、科技等 |
| `DIALOG` | 剧情对话 | 英雄对话与剧情词条，含主线剧情、特殊事件剧情等 |
| `BUILDING` | 建筑 | 城建系统词条，含各类建筑信息、布局、功能等 |
| `TUTORIAL` | 教程引导 | 功能教程引导词条 |
| `EVENT` | 活动 | 各类活动相关词条 |
| `BATTLEPASS` | 战令通行证 | 各类战令、商业化 BP 相关词条 |
| `HERO` | 英雄 | 英雄相关词条，含名称、介绍、技能、天赋等 |
| `MAIL` | 邮件 | 系统自动发送的邮件 |
| `MAP` | 大地图 | 大地图相关的功能 |
| `SETTING` | 设置 | 游戏内设置界面 |
| `...` | 待维护 | 根据项目需要补充 |

## 4. 模块与二级功能映射关系

以下为示例，后续需要本地化和研发根据项目开发进程持续维护。

| 所属 TAB | 模块名称 | 中文含义 |
|---|---|---|
| `ALLIANCE` | `TERRITORY` | 领土 |
| `ALLIANCE` | `GIFT` | 礼包 |
| `ALLIANCE` | `SKILL` | 技能 |
| `ALLIANCE` | `MEMBER` | 成员 |
| `ALLIANCE` | `LOG` | 日志 |
| `ALLIANCE` | `LEADERBOARD` | 排行榜 |
| `ALLIANCE` | `CALENDAR` | 日历/赛程 |
| `ALLIANCE` | `MANAGE` | 管理 |
| `ALLIANCE` | `BUILDING` | 建筑 |
| `ALLIANCE` | `RESOURCE` | 资源 |
| `ALLIANCE` | `SHOP` | 商店 |
| `BATTLEPASS` | `SEASON` | 赛季内战令 |
| `BATTLEPASS` | `DAILY` | 日常战令 |
| `BUILDING` | `WALL`, `TAVERN` | 城墙、酒馆；游戏内各类建筑名称 |
| `BUILDING` | `SKIN`, `EFFECT` | 建筑皮肤、特效装扮 |
| `DIALOG` | `MAIN` | 主线剧情 |
| `DIALOG` | `SCIPIO...` | 其他类型剧情，此处以 ROK 统帅叙事举例 |
| `HERO` | `SKILL` | 技能 |
| `HERO` | `LINE` | 台词 |
| `HERO` | `TALENT` | 天赋 |
| `HERO` | `NAME` | 名称 |
| `HERO` | `NICKNAME` | 昵称 |
| `HERO` | `TAG` | 标签 |
| `HERO` | `KEYWORD` | 关键词 |
| `HERO` | `BUFF` | 增益 |
| `...` | 待维护 | 根据项目需要补充 |

## 5. 文本类型列表

以下为示例，后续需要本地化和研发根据项目开发进程持续维护。

| 文本类别 | 写法 | 中文含义 |
|---|---|---|
| 名称 | `NAME` | 名称 |
| 描述 | `DESC` | 描述 |
| 标题 | `TITLE` | 标题 |
| 标题 | `SUBTITLE` | 副标题 |
| 标题 | `HEADER` | 表头/栏目标题，例如邮件或新闻中的概要说明 |
| 正文/说明 | `INTRO` | 简介/导言 |
| 正文/说明 | `CONTENT` | 正文内容，大段内容 |
| 正文/说明 | `INFO` | 游戏内点击 `i` 后出现的信息说明 |
| 提示 | `TIP` | 弹窗提示等 |
| 提示 | `ERROR` | 报错码 |
| 提示 | `NOTICE` | 系统通知 |
| 按钮 | `BTN` | 按钮文本 |
| 时间 | `TIME` | 具体时间周期，如 60 分钟 |
| 时间 | `COUNTDOWN` | 倒计时 |
| 时间 | `DATE` | 具体日期时间，如 2026 年 6 月 10 日 00:01:00 |
| 问答 | `Q` | 问题 |
| 问答 | `A` | 答案 |
| `...` | 待维护 | 根据项目需要补充 |

参考：原文包含一个 ROK 键值 AI 分类表格引用，标题为《【AI】ROK Devkey规范评估报告》，可作为分类参考。

## 6. 键值配置规范：何时需要拆分 Devkey

### 6.1 中文相同但场景不同，需拆分

当中文相同，但是类别、模块、使用端不同，需要拆分词条以区分翻译。

| 使用场景 | Devkey | 中文 | 英语 | 西语 |
|---|---|---|---|---|
| 点击此处后继续，移动端 | `LC_COMMON_MOBILE_TAP_QUIT` | 点击屏幕后继续 | Tap to Continue | / |
| 点击此处后继续，PC 端 | `LC_COMMON_PC_TAP_QUIT` | 点击屏幕后继续 | Click to Continue | / |
| 按钮，动词 | `LC_PVE_ATTACK_BUTTON` | 攻击 | Attack | Atacar |
| 英雄标签，名词 | `LC_HERO_TAG_VOICE3` | 攻击 | Attack | Ataque |
| 点击按钮完成解锁动作 | `LC_Graving_Unlock_BUTTON` | 解锁刻印 | Unlock Gravings | / |
| 功能已解锁提示 | `LC_Graving_Unlocked_TIPS` | 解锁刻印 | Gravings Unlocked | / |
| 任务，命令或要求去做某事 | `LC_QUEST_DAILY_2` | 击杀10只野怪 | / | / |
| 成就，某事已经完成 | `LC_ACHIEVEMENT_10` | 击杀10只野怪 | / | / |

判断规则：

- 同一中文在不同端、不同词性、不同文本类别、不同系统状态下可能有不同翻译时，必须拆分。
- 不要因为中文相同就复用同一个 Devkey。
- 拆分后的 Devkey 应清晰体现差异，例如端类型、文本类别、任务/成就语境等。

### 6.2 单复数词条需拆分

当同一个物品或表达在游戏内会以单数和复数两个场景复用，或变量可能为 1 也可能大于 1，需要拆分。

| 使用场景 | Devkey | 中文 | 英语 | 备注 |
|---|---|---|---|---|
| 同一个物品词条，单数场景 | `LC_STORE_ITM_EVENT_SPRINGFESTIVAL2025_1_N_SING` | 蟠虺铜钱 | Snake Token | 活动道具，掉落获得，单数 |
| 同一个物品词条，复数场景 | `LC_STORE_ITM_EVENT_SPRINGFESTIVAL2025_1_N_PL` | 蟠虺铜钱 | Snake Tokens | 活动道具，掉落获得，复数 |
| 词条中数字变量等于 1 | `LC_EVENT_MISIQUE_TASK_DESC_SING` | 通关`${value1}`次 | Clear the Pass `${value1}` time | `${value1}=1` |
| 词条中数字变量大于 1 | `LC_EVENT_MISIQUE_TASK_DESC_PL` | 通关`${value2}`次 | Clear the Pass `${value2}` times | `${value1}>1` |

判断规则：

- 变量值可能影响目标语言单复数时，至少拆分为单数和复数。
- 推荐使用 `SING` 和 `PL` 标记单复数。
- 不要让译文在运行时依赖一个无法表达单复数差异的单一词条。

### 6.3 剧情双性别需拆分

一切提到玩家、玩家参与的对话都建议配置两套完整文本，Devkey 使用 `FEMALE` 和 `MALE` 区分。

| 使用场景 | Devkey | 中文 | 英语 | 西语/示例语种 |
|---|---|---|---|---|
| 女性主角；当主角在他人对话中被提及时；影响代词、形容词、动词 | `LC_DIALOGUE_MAIN_1003_1_2_FEMALE` | 她真好。 | She is so nice. | Elle est très gentille. |
| 男性主角；当主角在他人对话中被提及时；影响代词、形容词、动词 | `LC_DIALOGUE_MAIN_1003_1_2_MALE` | 他真好。 | He is so nice. | Il est très gentil. |
| 女性主角；当其他人对主角说话时；影响名词、形容词 | `LC_DIALOGUE_MAIN_1004_1_2_FEMALE` | 你就是梅林大人吗？ | Are you Magister Merlin? | Êtes-vous Magistra Merlin ? |
| 男性主角；当其他人对主角说话时；影响名词、形容词 | `LC_DIALOGUE_MAIN_1004_1_2_MALE` | 你就是梅林大人吗？ | Are you Magister Merlin? | Êtes-vous Magister Merlin ? |
| 女性主角；当主角在发言时提到自己时；影响名词、形容词 | `LC_DIALOGUE_MAIN_1005_1_2_FEMALE` | 我就是梅林大人吗？ | Am I Magister Merlin? | Suis-je Magistra Merlin ? |
| 男性主角；当主角在发言时提到自己时；影响名词、形容词 | `LC_DIALOGUE_MAIN_1005_1_2_MALE` | 我就是梅林大人吗？ | Am I Magister Merlin? | Suis-je Magister Merlin ? |

判断规则：

- 玩家在对话中被提及时，若目标语言可能影响代词、形容词、动词，需拆分。
- 他人对玩家说话时，若目标语言可能影响名词、形容词，需拆分。
- 玩家自称时，若目标语言可能影响名词、形容词，需拆分。
- 推荐为相关剧情配置完整的 `FEMALE` 和 `MALE` 两套文本。

## 7. 常见键值书写与配置问题

### 7.1 排序错误

问题：叙事文本序号未补 0，导致剧情词条排序错误。

错误表现：

```text
LC_ALLIANCE_AUTO_SOCIAL_CHAT_1
```

可能排序为 `_1 -> _10 -> _11 -> _2`，无法按自然序 `1 -> 2 -> ... -> 14` 正确排列。

解决方案：

- 序号补 0。
- 示例：`PlayerTalk_0000000000000000101_Content`
- 可增加 `Narrative_Order`，且 `Narrative_Order` 补零。

问题：编号位置放在 Devkey 末尾，无法通过 Devkey 将名称和描述文本排序在一起。

错误示例：

```text
LC_HERO_SKILL_NAME_1
LC_HERO_SKILL_NAME_2
LC_HERO_SKILL_DESC_1
LC_HERO_SKILL_DESC_2
```

规范写法：

```text
LC_HERO_SKILL_1_NAME
LC_HERO_SKILL_1_DESC
```

### 7.2 Devkey 信息不全

问题：报错码文本缺少具体系统或模块。

错误示例：

```text
LC_ERROR_01
LC_ERROR_02
```

规范写法：

```text
LC_ALLIANCE_GIFT_ERROR_01
LC_ALLIANCE_GIFT_ERROR_02
```

说明：以上表示联盟系统内联盟礼物相关报错。

问题：缺少文本类别。

错误示例：

```text
LC_COMMON_EVOLUTION        进化
LC_COMMON_EXCHANGE         交换
LC_COMMON_MAP_MARK         标记
```

问题表现：无法确定这些词条是按钮、页面 Tab 名称、弹窗标题，或其他文本类型。

规范写法：

```text
LC_COMMON_EVOLUTION_TAB
LC_COMMON_EXCHANGE_BTN
LC_COMMON_MAP_MARK_BTN
```

### 7.3 TAB、模块、类别表意不清

问题：存在冗余信息。

错误示例：

```text
LC_KINGDOMWAR_ACHIEVEMENT_A_1
```

问题表现：该词条是成就名称，`_A` 是冗余信息。

规范写法：

```text
LC_KINGDOMWAR_ACHIEVEMENT_1_NAME
```

问题：存在意义不明的信息。

错误示例：

```text
LC_COMMON_BUILDING_STATE_2     采矿场
LC_COMMON_BUILDING_STATE_3     伐木场
LC_COMMON_BUILDING_STATE_4     工作台
```

问题表现：中文看起来是建筑名称，应将 `STATE` 修改为 `NAME`。

规范写法：

```text
LC_COMMON_BUILDING_2_NAME
LC_COMMON_BUILDING_3_NAME
LC_COMMON_BUILDING_4_NAME
```

### 7.4 表述不统一

问题：Devkey 各元素之间存在相同含义但不同写法。

错误或风险示例：

```text
LC_BATTLEFIELD_ENTER_BTN
LC_ALLIANCE_ARROWTOWER_REBUILD_BUTTON
```

问题表现：按钮文本同时存在 `_BUTTON` 和 `_BTN` 两种写法，会造成筛选和维护困难。

错误或风险示例：

```text
LC_ALLIANCE_ARMORY_DONATEPAGE_HINT1
```

问题表现：提示类文本可能同时存在 `_TIP`、`_TIPS`、`_HINT` 等多种写法。若语义相近但写法各异，会造成维护困难。

解决方案：

- 统一按钮文本类别写法，例如统一为 `BTN`。
- 若确实需要区分不同提示场景，可以定义清楚适用范围，例如弹窗提示用 `TIPS`，功能引导提示用 `HINT`。
- 一旦定义了差异，必须持续维护规范文档，并在同一项目内统一执行。

## 8. AI 创建 Devkey 时的输出要求

AI 创建 Devkey 时，应输出以下信息：

| 字段 | 必填 | 说明 |
|---|---|---|
| `devkey` | 是 | 生成的键值 |
| `tab` | 是 | 一级功能模块 |
| `module` | 是 | 二级功能模块 |
| `index_or_code` | 是 | 编号或代号 |
| `text_type` | 是 | 文本类型；若项目约定某类文本隐式省略，需说明原因 |
| `variant` | 否 | 单复数、性别、端类型等变体 |
| `source_text` | 是 | 中文源文本 |
| `usage_context` | 是 | 使用场景 |
| `split_reason` | 否 | 若拆分，说明拆分原因 |
| `notes` | 否 | 给研发或本地化的备注 |

推荐输出格式：

```yaml
devkey: LC_<TAB>_<MODULE>_<INDEX_OR_CODE>_<TEXT_TYPE>[_<VARIANT>]
tab: <TAB>
module: <MODULE>
index_or_code: <编号或代号>
text_type: <文本类型>
variant: <可选变体>
source_text: <中文>
usage_context: <使用场景>
split_reason: <如需拆分，写明原因>
notes: <备注>
```

## 9. AI 检查 Devkey 或文本时的检查清单

检查时按以下顺序判断：

1. 前缀是否为 `LC`。
2. 是否能识别一级功能 `<TAB>`。
3. `<TAB>` 是否属于已维护映射表；若不是，是否有新增理由。
4. 是否能识别二级功能 `<模块>`。
5. `<模块>` 是否与 `<TAB>` 匹配；若不是，是否有新增理由。
6. 是否包含稳定的编号或代号。
7. 是否包含清晰的文本类型，或有项目约定的省略理由。
8. 文本类型写法是否与项目规范一致，例如按钮统一使用 `BTN`。
9. 编号位置是否在文本类型之前，便于同一对象的 `NAME`、`DESC` 等聚合排序。
10. 序号是否需要补 0，以避免 `_1 -> _10 -> _2` 这类排序问题。
11. 中文相同但使用端、词性、文本类别、模块、任务/成就语境不同，是否已拆分。
12. 涉及单复数时，是否拆分为 `SING` 和 `PL` 或项目约定后缀。
13. 涉及玩家性别、剧情对话、玩家被提及或自称时，是否拆分为 `FEMALE` 和 `MALE`。
14. 是否存在冗余、意义不明或无法帮助定位语境的字段。
15. 同一含义是否存在多个写法，例如 `BTN` 与 `BUTTON`、`TIP` 与 `TIPS` 与 `HINT` 混用。
16. Devkey 是否能帮助译者理解语境；如果不能，应补充模块、文本类型或备注。

检查输出建议：

```yaml
result: pass | fail | warning
devkey: <被检查键值>
issues:
  - <问题描述>
suggested_devkey: <如需修改，给出建议键值>
reason: <依据本文档的规则说明原因>
```

