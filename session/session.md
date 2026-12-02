# 项目总控会话

## 项目概览
- 项目名称：Workbencch
- 项目目标：建立一个可持续沉淀策划工具、规则和复盘记录的工作台项目。
- 当前阶段：基础框架已初始化，`ux-text-requirements-generator` 已完成首轮测试
- 首个接入工具：`ux-text-requirements-generator`

## 当前全局状态
- 规则状态：已初始化 `rules/rules.md`
- 会话状态：已建立全局会话与首个需求级会话
- 错题体系：已建立目录与记录模板
- 术语体系：已初始化 `docs/beagle_glossary.md`
- 规范归档：已归档 `spec/rules-bootstrap-spec.md`
- 环境状态：`ux-text-requirements-generator` 依赖已安装，并通过 Python 导入校验
- 测试状态：已基于 `uxbench/pic/kvktest.jpg` 用新版脚本重新生成草案与 Excel
- 飞书状态：已完成 Feishu CLI 安装、skills 安装、配置初始化、用户态授权与云文档创建验证

## 目录总账
- `rules/`：项目规则、对话规范、执行原则
- `session/`：项目级与需求级状态跟踪
- `session/requirements/`：按工具或需求拆分的专项会话
- `mistakes/`：错题记录、分类归纳与防呆清单
- `spec/`：基础规范归档
- `docs/`：术语表与补充文档
- `.cursor/skills/ux-text-requirements-generator/`：首个已完成的 UX 转文本需求工具

## 工具总账
| 工具名 | 状态 | 说明 | 下一步 |
| --- | --- | --- | --- |
| `ux-text-requirements-generator` | 已接入，首轮测试完成 | 已完成环境校验，并使用 `.cursor/skills/ux-text-requirements-generator/scripts/build_ux_requirement_workbook.py` 重新生成 Excel | 继续补样例表与规则文档，提升识别准确度 |
| `planning-analytics-tracking` | 已接入，待实文档验证 | Cursor 项目级 Skill，读取飞书策划案并生成数据打点需求，优先尝试原生数据打点页签，不支持时回退为 `## 数据打点` 区块 | 使用真实策划案链接验证读取、页签调研、写回流程 |
| `planning-audio-requirements` | 已接入，持续纠偏中 | Cursor 项目级 Skill，读取飞书策划案和相关页签，先输出策划必看，再整理音乐、音效、配音需求，并内置音频需求页签固定样式规范 | 继续用真实策划案验证音乐判定边界、音效判定边界、复合功能拆分、配音需求抽取与写回格式 |
| `planning-announcement-requirements` | 已接入，ROK 已获文案认可 | Cursor 项目级 Skill，读取飞书策划案或详细方案，确认项目后生成面向玩家的版本公告文案；当前重点支持 ROK，COD/Beagle 仍需提供对应术语表和训练样本提升准确率 | 继续沉淀真实 ROK 案例；待 COD/Beagle 术语表和公告样本齐备后再扩展对应项目准确率 |
| `levelpoints-navmesh-viewer` | 已接入，Electron 桌面封装进行中 | Cursor 项目级 Skill，读取 Beagle NavMesh 与 Unity LevelEditor `LevelPoints.json`，生成分区和点位图层可切换的 HTML 预览，并检查点位是否在主连通 NavMesh 上；已新增 Electron 桌面窗口封装工程 | 构建并验证 `tools/levelpoints-electron-viewer/` 的 Windows portable exe |
| `levelpoints-html-editor-writeback` | 已接入，待 HTML 编辑 UI 对接 | Cursor 项目级 Skill，为 LevelPoints HTML 预览补充编辑补丁协议与 Unity 可读 JSON 反写脚本；默认生成新文件，不直接覆盖源 `LevelPoints.json` | 将现有 `levelpoints_navmesh.html` 接入编辑面板、导出补丁和写回后复查流程 |
| `game-early-experience-breakdown` | 严格契约与写回模块完成，待真实端到端验证 | 按渐进时间粒度拆解游戏录屏，输出结构化七维 `analysis.json`、离线 HTML 查看器和事务化飞书新页签写回 | 使用真实录屏和目标 Sheet 验证抽帧、页面加载、扩列、样式及失败回滚 |

## 变更记录
| 日期 | 事项 | 影响范围 | 备注 |
| --- | --- | --- | --- |
| 2026-04-02 | 初始化项目基础目录与规则框架 | 全项目 | 基于 `rules-bootstrap-spec` 创建 |
| 2026-04-02 | 接入 `ux-text-requirements-generator` 作为首个工具对象 | `.cursor/skills/ux-text-requirements-generator/`、`session/requirements/uxskill.md` | 后续进行环境验证与工具测试 |
| 2026-04-02 | 完成 `ux-text-requirements-generator` 环境搭建 | `.cursor/skills/ux-text-requirements-generator/` | 使用 `py -3` 安装依赖并完成导入校验 |
| 2026-04-02 | 完成 `uxskill` 首轮测试 | `uxbench/output/`、`tools/build_ux_requirement_workbook.py` | 生成配置、扁平化草案与 Excel 产物 |
| 2026-04-02 | 改用新版 workbook 脚本重生成 | `uxbench/output/`、`.cursor/skills/ux-text-requirements-generator/scripts/build_ux_requirement_workbook.py` | 已删除上一版输出，并基于新脚本重新导出 |
| 2026-04-02 | 新增 Feishu CLI 部署与文档操作规范 | `spec/feishu-cli-deployment-and-doc-ops-spec.md` | 固化安装、授权、建文档与建文件夹权限差异 |
| 2026-05-11 | 新增策划案数据打点 Skill | `.cursor/skills/planning-analytics-tracking/`、`session/requirements/planning-analytics-tracking.md` | 固化飞书策划案读取、埋点表生成、原生页签优先与章节回退流程 |
| 2026-05-11 | 纠偏数据打点输出格式 | `.cursor/skills/planning-analytics-tracking/`、`mistakes/data-tracking-output-format.md`、`session/requirements/planning-analytics-tracking.md` | 改为块状表结构，公共维度单独成块，去掉字段归属与逐行负责策划 |
| 2026-05-12 | 补充数据打点二次询问规范 | `.cursor/skills/planning-analytics-tracking/`、`session/requirements/planning-analytics-tracking.md` | 对范围、归属、公共维度、枚举、写回方式、负责人等关键不确定点要求先确认 |
| 2026-05-12 | 新增美术需求读取黑名单 | `.cursor/skills/planning-analytics-tracking/`、`mistakes/data-tracking-art-requirements-source.md`、`session/requirements/planning-analytics-tracking.md` | 美术/视觉/资源/动效/音频等中间交付默认不作为功能实现口径生成打点字段 |
| 2026-05-12 | 修正数据打点表名与字段类型口径 | `.cursor/skills/planning-analytics-tracking/`、`session/requirements/planning-analytics-tracking.md` | 表名默认不用下划线，字段类型统一只输出 string |
| 2026-05-12 | 参考数据组埋点方案 Skill 并纠偏 | `.cursor/skills/planning-analytics-tracking/`、`session/requirements/planning-analytics-tracking.md` | 仅保留“字段服务明确指标”原则，撤回记录时机、端侧建议、关联说明等数据组方案字段 |
| 2026-05-12 | 增加打点需求描述总览格式 | `.cursor/skills/planning-analytics-tracking/`、`session/requirements/planning-analytics-tracking.md` | 输出最前面增加功能名、需求描述、目的三列表，用于先汇总参与率、胜率、战斗时间等指标问题 |
| 2026-05-12 | 修正需求描述总览行数规则 | `.cursor/skills/planning-analytics-tracking/`、`session/requirements/planning-analytics-tracking.md` | 总览行数按文档实际指标决定，不受参考示例三行限制 |
| 2026-05-12 | 补充详细方案图片读取规则 | `.cursor/skills/planning-analytics-tracking/`、`mistakes/data-tracking-missed-image-reading.md`、`session/requirements/planning-analytics-tracking.md` | 核心方案在截图/长图/流程图中时必须先读图，无法识别则二次询问 |
| 2026-05-12 | 新增 PA 广告打点需求文档 | `docs/ROK_火山危机_PA广告打点需求.md` | 基于飞书原始设计文档与本地最终 HTML 文件生成 PA 试玩漏斗、选择、交互和结局 CTA 打点需求 |
| 2026-05-12 | 新增策划案音频需求 Skill | `.cursor/skills/planning-audio-requirements/`、`session/session.md` | 固化飞书策划案读取、关键场景屏音乐需求判断、音效需求提示文本与参考页签样式回退规则 |
| 2026-05-13 | 纠偏音频需求新场景与音效拆分规则 | `.cursor/skills/planning-audio-requirements/`、`mistakes/audio-requirements-missed-new-scene-and-sfx-splitting.md`、`session/session.md` | 新场景进入需考虑音乐循环；音效需求按功能拆分，覆盖点击、交互、动画和反馈 |
| 2026-05-13 | 补充音频需求配音规则 | `.cursor/skills/planning-audio-requirements/`、`mistakes/audio-requirements-missed-voiceover-dialogue.md`、`session/session.md` | 方案中出现对话、台词或带说话人的提示时，单独输出配音需求并列明说话人、情绪、场景触发 |
| 2026-05-13 | 补充音乐需求判定条件 | `.cursor/skills/planning-audio-requirements/`、`session/session.md` | 增加战斗/副本、活动/节日、叙事/剧情、视频演示、不确定全屏系统界面的音乐需求判断规则 |
| 2026-05-13 | 补充音效需求判定条件 | `.cursor/skills/planning-audio-requirements/`、`session/session.md` | 增加页面 UI 交互、场景氛围音、动画与特效动作反馈、视频音效的判断规则 |
| 2026-05-13 | 补充配音需求判定条件 | `.cursor/skills/planning-audio-requirements/`、`session/session.md` | 明确角色或系统有文案/台词且需要发声讲话时，即纳入配音需求 |
| 2026-05-13 | 补充音频需求前置说明格式 | `.cursor/skills/planning-audio-requirements/`、`session/session.md` | 输出最前面增加提需求准备说明，提示策划准备可视化参考、情绪/竞品参考，并及时同步前置变更 |
| 2026-05-13 | 固化音频需求页签样式规范 | `.cursor/skills/planning-audio-requirements/`、`session/session.md` | 从参考页签导出 xlsx 解析真实样式，记录标题、分区、条目、字段标签与正文的颜色、字体、布局规则 |
| 2026-05-13 | 修正音频需求样式主黄色 | `.cursor/skills/planning-audio-requirements/`、`session/session.md` | 标题与黄色分区主色统一改为 `#FAC603`，浅黄色变体保留为 `#FAF1D1` |
| 2026-05-13 | 修正音频需求前置标题与对齐 | `.cursor/skills/planning-audio-requirements/`、飞书 `Li6mQ` 页签、`session/session.md` | 将 `提需求准备说明` 改为 `策划必看`，并重设页签文本对齐规则 |
| 2026-05-13 | 纠偏音频需求字号、深灰底字色与字段标签列 | `.cursor/skills/planning-audio-requirements/`、`mistakes/audio-requirements-style-and-field-label-layout.md`、飞书 `Li6mQ` 页签、`session/session.md` | 深灰底 `#3A3E43` 固定白字，恢复大标题 36 号加粗，字段标签从 `B` 列移到 `C` 列 |
| 2026-05-13 | 生成小队系统音频需求页签 | 飞书 `PwD6siU0HhfVyvtD48mczKZSnJb` / `2caZoc`、`session/session.md` | 基于小队-副本界面开发详细方案、匹配规则、副本战斗预期与界面文本，生成 `音频需求` 页签，包含音乐需求、音效需求与待确认事项 |
| 2026-05-13 | 修复小队系统音频需求文本可见性与行高 | `.cursor/skills/planning-audio-requirements/`、`mistakes/audio-requirements-style-and-field-label-layout.md`、飞书 `2caZoc` 页签、`session/session.md` | 为长文本手动加入换行，并按实际内容行重设行高，避免视觉截断和空白行过高 |
| 2026-05-13 | 新增飞书文档写入特别流程规范 | `spec/feishu-document-writing-special-flow-spec.md`、`rules/rules.md`、`.cursor/skills/planning-audio-requirements/`、`.cursor/skills/planning-analytics-tracking/`、`session/session.md` | 将文本缺失、行高、合并错位、颜色字号覆盖、固定行号偏移等问题沉淀为通用飞书写入前置流程，供所有写回飞书的 Skill 调用 |
| 2026-05-13 | 修正音频配音需求气泡窗口径 | `.cursor/skills/planning-audio-requirements/`、`mistakes/audio-requirements-missed-voiceover-dialogue.md`、飞书 `2caZoc` 页签、`session/session.md` | 普通 UI/IM/组队申请气泡窗文案不默认作为配音需求，除非明确要求语音播报或角色/系统发声 |
| 2026-05-13 | 收紧小队系统音频需求行高 | `spec/feishu-document-writing-special-flow-spec.md`、飞书 `2caZoc` 页签、`session/session.md` | 将两行长文本行高从偏高值收紧到约 45pt，较长关键交互保留约 51pt，并补充导出复查真实行高要求 |
| 2026-05-13 | 补充飞书表格模拟 autofit 行高流程 | `spec/feishu-document-writing-special-flow-spec.md`、`.cursor/skills/planning-audio-requirements/`、飞书 `2caZoc` 页签、`session/session.md` | 飞书 API 未确认支持真正自动适应行高，改为完成后读取所有行并按显式换行/文本长度逐行计算 `fixedSize`，再导出复查 |
| 2026-05-14 | 生成联盟数据打点需求页签 | 飞书 `B6B4sUCt7hV4qktXqGacaiYqnCb` / `1Zi77i`、`session/session.md` | 基于 `详细方案`、联盟礼物数值与投放、联盟权限、报错码页签生成 `数据打点` 页签；跳过 `美术需求`，并导出 xlsx 复查标题、行高、列宽与样式 |
| 2026-05-15 | 生成任务系统数据打点需求页签 | 飞书 `NM4jsTdlmhAg3ytvX0hcTpoqnpe` / `DhL5C`、`session/session.md` | 基于 `beagle - 任务系统` 的任务底层逻辑、任务类型、显示、引导、完成条件、FTE/分线岛主线等页签生成 `数据打点` 页签，并导出 xlsx 复查标题、行高、列宽与样式 |
| 2026-05-15 | 生成日课系统数据打点需求页签 | 飞书 `O5EzsKENghvahQt1uJycn6m1n7g` / `2zoq1G`、`session/session.md` | 基于 `beagle - 日课系统` 的 `详案（7日版本）`、UI需求和文本需求生成 `数据打点` 页签；`殊途同归方向` 标注 7 日不做，仅作为待确认后续方向，并导出 xlsx 复查标题、行高、列宽与样式 |
| 2026-05-15 | 生成图鉴系统数据打点需求页签 | 飞书 `DCyKsIVbyhkfxWtY0elc1BmynTe` / `3NPYRy`、`session/session.md` | 基于 `beagle - 图鉴系统` 的详案、图鉴任务配置、UI需求和文本需求生成 `数据打点` 页签；参考/CP/反馈仅作为辅助背景，并导出 xlsx 复查标题、行高、列宽与样式 |
| 2026-05-15 | 生成功能解锁数据打点需求页签 | 飞书 `ZyVWsEuAAhARJ1tiivXcl1krnUd` / `42FLkk`、`session/session.md` | 基于 `Beagle - 功能解锁` 的详案、功能解锁 list、UI需求和文本需求生成 `数据打点` 页签；隐藏 FTE 讨论与功能 List 仅用于核对范围，并导出 xlsx 复查标题、行高、列宽与样式 |
| 2026-05-15 | 生成支线任务数据打点需求页签 | 飞书 `Lt7nsXG2IhhPx1tRQf4cuflSnac` / `om1Ww`、`session/session.md` | 基于 `beagle - 支线任务` 的总览、详案、UI需求和文本需求生成 `数据打点` 页签；参考页签仅作背景，并导出 xlsx 复查标题、行高、列宽与样式 |
| 2026-05-15 | 生成设置界面数据打点需求页签 | 飞书 `NWtVs3TnQh7uCotFnXrcXyZFnwd` / `15ujTy`、`session/session.md` | 基于 `设置界面` 的详细方案、方案和外部 push 页签生成 `数据打点` 页签；界面参考仅作背景，并导出 xlsx 复查标题、行高、列宽与样式 |
| 2026-05-15 | 优化数据打点明细表结构规则 | `.cursor/skills/planning-analytics-tracking/SKILL.md`、`.cursor/skills/planning-analytics-tracking/reference.md`、`session/session.md` | 保持 `## 需求描述总览` 不变；对设置项、开关、滑条、多档选择、功能列表和 push 类型优先输出 `change_type / content_key / 中文分类 / 备注 / UI类型` 轻量映射表，复杂玩法事件才使用字段块 |
| 2026-05-15 | 覆盖设置界面数据打点为轻量结构 | 飞书 `NWtVs3TnQh7uCotFnXrcXyZFnwd` / `15ujTy`、`session/session.md` | 按数据组反馈覆盖原 `数据打点` 页签内容，保留 `## 需求描述总览`，将明细改为 `settingchange`、`settingaction`、`settingpush` 轻量映射表，并导出 xlsx 复查旧冗余列已清空 |
| 2026-05-15 | 生成 CBT 触发教程数据打点需求页签 | 飞书 `AH9QsCTgyh5ByitivhVc6V4Rnod` / `2Nk9I4`、`session/session.md` | 基于 `beagle - CBT 触发教程需求list` 的 Base 视图导出内容生成 `数据打点` 页签；按新规则使用 `tutorialtrigger`、`tutorialsupport` 轻量映射表，并导出 xlsx 复查标题、表头和样式 |
| 2026-05-15 | 修正数据打点结构判断规则 | `.cursor/skills/planning-analytics-tracking/SKILL.md`、`.cursor/skills/planning-analytics-tracking/reference.md`、`session/session.md` | 参考 `比格 数据埋点设计` 的客户端/服务器设计页、`FTE步骤`、`settingchange`、`uiclick` 等结构，将规则改为先判断上报端、承接表、记录粒度和明细结构，再决定输出事件字段块、枚举维表或两者组合，避免硬套轻量映射表 |
| 2026-05-18 | 生成联盟音频需求页签 | 飞书 `B6B4sUCt7hV4qktXqGacaiYqnCb` / `3Z0Mwg`、`session/session.md` | 基于 `详细方案`、联盟界面包装方案和联盟礼物包装生成 `音频需求` 页签；包含策划必看、音乐需求、6 个音效交互块与待确认事项，并导出 xlsx 复查标题、行高和合并区域 |
| 2026-05-19 | 生成表情系统音频需求页签并试加切图字段 | 飞书 `A6SwsrrhjhoWgrtSBbQcs8LAnGf` / `1OPsSk`、`session/session.md` | 基于 `详细方案`、`表情汇总`、`文本需求`、`配置结构` 生成 `音频需求` 页签；按音频反馈在每个音效细分项新增 `对应切图` 行，引用详细方案图片所在行；飞书图片写入 API 返回 `95201 server error`，本轮先保留文字定位引用 |
| 2026-05-19 | 固化音频需求对应切图规则 | `.cursor/skills/planning-audio-requirements/SKILL.md`、`session/session.md` | 根据音频同学反馈，将 `对应切图` 纳入音乐/音效细分需求固定字段；优先引用详细方案已有图片，无法复制图片实体时保留来源页签、行号/单元格和画面摘要 |
| 2026-05-19 | 优化音频需求切图显示样式 | 飞书 `A6SwsrrhjhoWgrtSBbQcs8LAnGf` / `1OPsSk`、`.cursor/skills/planning-audio-requirements/SKILL.md`、`session/session.md` | 使用表格浮动图片接口把详细方案已有图片直接显示到 `对应切图` 行；清空切图来源文字和 `策划补充提示` 行，并将规则改为有图时不再输出策划补充提示 |
| 2026-05-19 | 修正音效需求报错反馈口径 | 飞书 `A6SwsrrhjhoWgrtSBbQcs8LAnGf` / `1OPsSk`、`.cursor/skills/planning-audio-requirements/SKILL.md`、`session/session.md` | 删除表情系统音频需求中的“表情发送失败与错误提示反馈”音效块；规则补充普通报错、发送冷却、内容不存在等轻量 UI 错误反馈不单独拆音效需求 |
| 2026-05-19 | 重写小队系统音频需求页签 | 飞书 `PwD6siU0HhfVyvtD48mczKZSnJb` / `2caZoc`、`session/session.md` | 按最新音频规则原地重写 `音频需求` 页签；音乐/音效细分项增加直接显示的 `对应切图` 浮动图片，删除 `策划补充提示`，并避免普通反馈文本/报错单独拆音效需求 |
| 2026-05-19 | 收紧音频需求切图来源规则 | 飞书 `PwD6siU0HhfVyvtD48mczKZSnJb` / `2caZoc`、`.cursor/skills/planning-audio-requirements/SKILL.md`、`session/session.md` | 按反馈将默认切图来源收紧为仅使用 `详细方案` 图片；未特殊说明或未单独提供图片时不再取其他页签图片，并替换小队音频需求中来自非详细方案的切图 |
| 2026-05-19 | 增加音频需求登记 Base 流程 | 飞书 Base `AZHgbHFazaDLLBs50cJcoJhKnMf` / `tblfT7sBWJXgRqXY`、`.cursor/skills/planning-audio-requirements/SKILL.md`、`session/session.md` | 生成并写回音频需求后，若用户指定统一登记 Base，需要新增登记记录并只填写策划案链接、需求任务名和对应操作者策划名字；已为小队音频需求新增测试记录 `recvk4jHYYxbp4` |
| 2026-05-19 | 固化音频需求 Base 登记 SOP | `.cursor/skills/planning-audio-requirements/SKILL.md`、`session/session.md` | 将已跑通的 Base 登记流程写入 Skill：包含 7 日版本登记表 token/表 ID/视图 ID、字段映射、最小权限、人员字段 open_id 规则，以及 Windows 下用 Python 传 JSON 的写入方式 |
| 2026-05-19 | 调整音频需求 Base 登记为二次确认 | `.cursor/skills/planning-audio-requirements/SKILL.md`、`session/session.md` | 将需求管理表登记从生成后同步写入改为生成完成后先询问用户是否需要添加；仅在用户二次确认后才写入 Base，未确认时不新增记录 |
| 2026-05-19 | 重新生成联盟音频需求页签 | 飞书 `B6B4sUCt7hV4qktXqGacaiYqnCb` / `3Z0Mwg`、`session/session.md` | 按最新音频规则重写联盟 `音频需求` 页签；为 1 个音乐需求和 6 个音效需求补充详细方案来源的对应切图，移除 `策划补充提示`，并导出 xlsx 复查 7 张图片、行高和分区结构 |
| 2026-05-20 | 修正联盟数据打点需求页签 | 飞书 `B6B4sUCt7hV4qktXqGacaiYqnCb` / `lpViU`、`session/session.md` | 移除误写入页签的结构选型说明，仅保留正式数据打点交付内容；按数据打点页签格式补充合并、标题/分区/表头样式、列宽与行高，并导出 xlsx 复查 |
| 2026-05-21 | 新增公告需求生成 Skill | `.cursor/skills/planning-announcement-requirements/`、`README.md`、`session/session.md` | 固化读取策划详细方案生成玩家版本公告的流程；生成前确认 ROK/COD/Beagle 项目，首版接入 ROK 文案术语库和 ROK 版本公告内容表字段规则 |
| 2026-05-21 | 细化活动类公告生成规则 | `.cursor/skills/planning-announcement-requirements/`、`session/session.md` | 根据付费追赶活动测试反馈，要求活动类公告必须读取背景、参与对象、开放节点、持续时间、参与次数、购买/兑换上限、奖励、商店解锁和限制例外；优化活动需用玩家视角解释为什么要改 |
| 2026-05-21 | 增加规则说明型公告识别规则 | `.cursor/skills/planning-announcement-requirements/`、`session/session.md` | 根据装备冲刺可购买次数文案对比，新增规则说明型公告结构：背景原因、核心规则对象、关键定义、条件分支、计算公式、负向规则、共享/动态规则和移民/赛季限制 |
| 2026-05-21 | 补充活动替代旧活动公告口径 | `.cursor/skills/planning-announcement-requirements/`、`session/session.md` | 根据“中期结算”文案反馈，新增活动若取消或替代旧活动，短版版本公告需优先写清新增活动、开放范围、替代关系、核心得分行为和奖励结算方式，避免展开成规则说明页 |
| 2026-05-21 | 系统读取 ROK 历史公告润色口径 | `.cursor/skills/planning-announcement-requirements/`、`mistakes/announcement-reference-not-read.md`、`session/session.md` | 读取 ROK 版本公告内容表所有页签的润色相关列，修正 Skill 为必须读取 `reference.md`，并在 reference 中沉淀润色列权威优先级、常用句式、先锋体验、规则限制、外观装扮和国服/国际服差异写法 |
| 2026-05-21 | 深读 ROK 1108-1092 公告样本 | `.cursor/skills/planning-announcement-requirements/reference.md`、`session/session.md` | 读取 1108 至 1092 页签 A:G 内容，对比公告内容、备注和润色差异，补充策划口语转公告口径、权限称谓、测试范围、术语纠偏、实际效果边界、版本范围、任务奖励替换和 AI 润色反例规则 |
| 2026-05-26 | 纠偏数据打点页签写入漏格式 | `.cursor/skills/planning-analytics-tracking/SKILL.md`、`mistakes/data-tracking-sheet-format-missed.md`、`session/session.md` | 将飞书电子表格数据打点写回的完成标准改为内容写入、格式应用、内容复查、合并/元数据复查和导出 xlsx 视觉复查；禁止只用 `sheets +read` 判定交付完成 |
| 2026-06-09 | 新增 LevelPoints NavMesh Viewer Skill | `.cursor/skills/levelpoints-navmesh-viewer/`、`session/requirements/levelpoints-navmesh-viewer.md`、`README.md` | 读取默认大地图 NavMesh 与 `Level_9/LevelPoints.json`，生成 `artifacts/levelpoints_navmesh.html`，并补齐 agent 入口和会话账本 |
| 2026-06-09 | 增强 LevelPoints 点位显示效果 | `.cursor/skills/levelpoints-navmesh-viewer/`、`artifacts/levelpoints_navmesh.html`、`session/requirements/levelpoints-navmesh-viewer.md` | 点位改为彩色光晕、白色底圈、彩色核心和深色描边，缩放后显示短标签；仅增强可视化，不改变点位分类口径 |
| 2026-06-09 | 新增 LevelPoints HTML 编辑写回 Skill | `.cursor/skills/levelpoints-html-editor-writeback/`、`README.md`、`session/session.md` | 根据明确需求开启点位编辑能力：HTML 负责导出编辑补丁，本地脚本将补丁应用到原始 `LevelPoints.json` 结构并生成 Unity 可读的新 JSON 文件 |
| 2026-06-09 | 新增 LevelPoints Electron 桌面封装工程 | `tools/levelpoints-electron-viewer/`、`.cursor/skills/levelpoints-navmesh-viewer/`、`README.md`、`session/requirements/levelpoints-navmesh-viewer.md` | 将现有 HTML Viewer 封装为 Electron 系统窗口应用，主进程负责设置工程根目录，并按固定相对路径刷新读取源文件 |
| 2026-06-10 | 修正 Beagle_MapLP 连通性与点位筛选 | `.cursor/skills/levelpoints-navmesh-viewer/scripts/visualize_levelpoints_navmesh.py`、`artifacts/levelpoints_navmesh.html`、`tools/levelpoints-electron-viewer/dist-final/Beagle_MapLP 0.1.0-connectivity-filter-fix.exe` | 连通性检查改为油漆桶光标、独立 polygon 面涂色并临时隐藏点位；左侧点位筛选新增搜索、全选/全不选，以及按 Obj/PetMonster/Team/NPC 数量排序的大分类 |
| 2026-06-10 | 修复刷新后 ObjID 分类拆分 | `.cursor/skills/levelpoints-navmesh-viewer/scripts/visualize_levelpoints_navmesh.py`、`artifacts/levelpoints_navmesh.html`、`tools/levelpoints-electron-viewer/dist-final/Beagle_MapLP 0.1.0-objid-refresh-fix.exe` | 点位分类、颜色和筛选 key 固定使用纯 `ObjID`，避免刷新后因显示名缺失或变化把相同 ObjID 拆成多个类型；刷新时按相同 ObjID 尽量继承显示名和标签 |
| 2026-06-10 | 更换 Beagle_MapLP 应用图标 | `tools/levelpoints-electron-viewer/assets/appicon.png`、`tools/levelpoints-electron-viewer/assets/icon.ico`、`tools/levelpoints-electron-viewer/src/main.js`、`tools/levelpoints-electron-viewer/dist-final/Beagle_MapLP 0.1.0-appicon.exe` | 窗口图标改用 `appicon.png`，并由该 PNG 重新生成 Windows 打包所需 `icon.ico`；最新可运行包为 `Beagle_MapLP 0.1.0-appicon.exe` |
| 2026-06-10 | 更新透明图标并恢复 ObjID 名字显示 | `.cursor/skills/levelpoints-navmesh-viewer/scripts/visualize_levelpoints_navmesh.py`、`tools/levelpoints-electron-viewer/assets/appicon.png`、`tools/levelpoints-electron-viewer/assets/icon.ico`、`tools/levelpoints-electron-viewer/dist-final/Beagle_MapLP 0.1.0-transparent-icon-interactive-names.exe` | 对 `appicon.png` 去除棋盘格背景并保留主体透明边缘；HTML payload 嵌入 `InteractiveObj.xlsx` 名字表，刷新时按 ObjID 查表恢复名字显示，同时分类/颜色/筛选 key 仍保持纯 ObjID 合并 |
| 2026-06-22 | 生成 015C 玩测反馈集中总结 Doc | 飞书 `NWNndeQY1oUuScxrKUYc9l8snsh`、`.cursor/tmp/015C_feedback_summary.md`、`.cursor/tmp/015C_feedback_summary_rich.xml`、`session/session.md` | 读取 `BEAGLE 版本试玩说明及反馈收集` 的 `015C版本反馈收集（7天乐玩测）` 页签，统计约 704 条有效文字反馈和 533 张内嵌图片，按主要反馈点、舆情浓度、战斗/社交/渐进/经济/叙事板块生成只总结不建议的飞书 Doc；后续按反馈补入来源文档链接、源表行号、原文摘录、截图引用说明、板块子类拆分，并上传 9 张代表截图后用 XML 内联到对应章节；因旧版 `docs +update` 多行写入异常，更新 lark-cli 至 1.0.56 后改用 `drive +import` 与新版 `overwrite @file` 写入 |
| 2026-06-30 | 修正 Machinations HTML 原坐标复原流程 | `artifacts/machinations/albion-machinations-raw-coordinate.html`、`mistakes/machinations-html-coordinate-fidelity.md`、`session/session.md` | 用户要求校验导出的 Machinations 图数据时，改为优先按 XML 原始 `x/y/width/height` 复原节点位置，不再用语义重排替代原坐标视图；同时沉淀 HTML JSON 注入与编码检查项 |
| 2026-06-30 | 固化 Machinations 抓取到 Web 复原规范 | `spec/machinations-capture-to-web-preview-spec.md`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 将浏览器抓取 `/diagram/open` 响应、解析 XML、生成原坐标 HTML 的流程写成 spec；HTML 增加图例说明与鼠标左键拖动画布 |
| 2026-06-30 | 增加 Machinations 半自动更新脚本 | `tools/machinations/browser_capture_snippet.js`、`tools/machinations/update_machinations_preview.py`、`spec/machinations-capture-to-web-preview-spec.md`、`session/session.md` | 提供浏览器登录态抓取 `/diagram/open` 响应的控制台脚本，以及从 `machinations-capture.json` 生成原坐标 HTML 的本地脚本 |
| 2026-06-30 | 增加 Albion Machinations 讨论重绘视图 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`spec/machinations-capture-to-web-preview-spec.md`、`session/session.md`、`mistakes/machinations-redraw-preserve-confirmed-structure.md` | HTML 默认保留原坐标复原图，并新增可切换的讨论重绘图；重绘图保留已确认的 T1-T4/T5-T6/T7-T8 装备分级链路，只重构后半段玩家交易银币、黑市 NPC 系统银币流入、野怪掉落装备库、PvP 装备破坏、黑市回收销毁和市场价格信号反馈 |
| 2026-06-30 | 优化 Albion 讨论重绘图右侧布局 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 按用户反馈拉开装备流向右侧连线距离，重排右侧节点；将 `本地交易行库存装备`、`黑市 NPC 银币流入统计`、`玩家交易银币池` 放到更明显的右侧主位置，并用测试约束重点节点位置和间距 |
| 2026-06-30 | 补充 Albion 讨论重绘图流向数值标注 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 为三档装备流向补充讨论比例：低阶 45% 卖单 / 45% 黑市 / 10% 自用 PvP，中阶 40% 卖单 / 30% 黑市 / 20% 公会 / 10% 自用 PvP，高阶 25% 卖单 / 20% 黑市 / 35% 公会 / 20% 自用 PvP；同时标注黑市 NPC 付款、黑市销毁比例、PvP 破坏率和交易费用 sink 公式口径 |
| 2026-06-30 | 拆分 Albion 黑市收购价并恢复角色标记 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 将单一 `black_market_buy_price` 拆为 T1-T4/T5-T6/T7-T8 三档黑市收购价，银币流入按各档成交数量乘各档价格汇总；恢复采集者、精炼者、制造者、市场商人、跨城运输者、PvP 战斗玩家、PvE 刷取玩家和公会后勤等角色 Register，并用状态线标记其驱动环节 |
| 2026-06-30 | 增加讨论重绘图说明折叠 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 将视图说明区域改为可折叠组件，页面初始和切换到 `讨论重绘图` 时默认折叠，保留按钮用于展开/收起说明 |
| 2026-06-30 | 拉宽 Albion 讨论重绘图布局 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 将讨论重绘图右侧节点整体外扩并拉开纵向间距，要求重点节点位于更右侧且视图宽度不低于 4400；连线文字改为按曲线方向错开，减少装备流向和价格公式文字遮挡 |
| 2026-06-30 | 输出 Albion 讨论重绘图连线填写清单 | `artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按 Machinations 的 Resource/State 线规则，列出讨论重绘图每条连线的备注、应填写的数值/公式和留空含义，便于回到 Machinations 手工补线与校验 |
| 2026-06-30 | 将 Albion 讨论重绘图公式全部数值化 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按用户反馈移除 `black_price`、`black_qty`、`trash_share`、`destroy_rate`、`crafting_fee`、`公式留空` 等占位写法；所有重绘图连线均填入可直接用于 Machinations 的数值或百分比，并同步重写连线填写文档 |
| 2026-06-30 | 修正 PvE 行为节点 Machinations 语义 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`mistakes/machinations-behavior-node-not-source.md`、`session/session.md` | 将 `PvE 击杀/开箱` 从 Source 改为 Gate，并将其到 `野怪掉落装备库` 的连线从 Resource 改为 State；全局约束讨论重绘图唯一 Source 为 `资源采集`，避免把玩家行为误画成资源源头 |
| 2026-07-01 | 明确交易行库存装备出库口 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 读取最新抓取数据后，将讨论重绘图中的 `成交撮合` 改为 `交易行成交出库`，`玩家装备使用` 改为 `玩家装备持有/使用`；明确 `本地交易行库存装备 -> 交易行成交出库 -> 玩家装备持有/使用` 是买单成交后的装备出口，同时保留 `交易行成交出库 -> 玩家交易银币池` 表达卖家所得 |
| 2026-07-01 | 基于新抓取图重做 Albion 讨论重绘图 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 根据最新原图的 58 节点/95 连线数据，同步讨论重绘图的制造产出、装备分流、黑市收购价和 PvE 回流：黑市价改为 20/40/100，制造产出改为 100/50/10，PvE 回流改为 `PvE掉落库 -> PvE掉落分拣 -> 三档装备库存`，并更新连线填写文档 |
| 2026-07-01 | 修复 Albion HTML 连线箭头可见性 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 将 SVG 连线从单一 `currentColor` 箭头改为资源线、状态线、问题线各自明确颜色的 marker；连线终点从节点中心退到节点边缘，避免箭头被节点图形覆盖；新增测试约束箭头 marker 和边缘终点函数 |
| 2026-07-01 | 将讨论重绘图改为原图局部修正版 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`mistakes/machinations-redraw-overbroad-layout.md`、`session/session.md` | 按用户硬约束，讨论重绘图不再全局重排；改为复制最新原图 58 个节点和 95 条连线，只局部修改节点 `1148`、`678` 与连线 `1164`、`1170`、`1171`，未列为问题的节点和连线保持原坐标、原布局、原标签 |
| 2026-07-01 | 修正交易行 Gate 与补回公会链路 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按用户反馈，`交易行成交出库` 从 Converter 改为 Gate，`买单 -> 交易行成交出库` 改为 State 需求触发，避免装备资源类型被 Converter 抹平；新增 `公会装备仓库`、`公会后勤` 及高阶公会补给/战斗发装局部连线，商人倒卖原图链路保持不变 |
| 2026-07-01 | 删除交易成交到总银币池错误连线 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按用户反馈，讨论重绘图删除 `1162`（交易行成交出库 -> 玩家银币池/卖家所得），避免玩家间交易被误读为创造总银币；补充 `T5~T6装备库存 -> 公会装备仓库` 常规补给线，并将 T7~T8 公会补给标注为高阶/精英补给 |
| 2026-07-01 | 同步新版抓取并接入套利运输模块 | `artifacts/machinations/machinations-capture.json`、`tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 同步下载目录新版 `Albion 权重守恒修正版` 抓取资源，原图更新为 73 节点/109 连线；讨论重绘图适配新版 `2701 交易行成交`，删除 `1186 商人套利 -> 玩家银币池`，新增 `外城低价库存`、`商人利润统计`、`运输损耗` 和跨城运输资源流，明确套利为玩家间利润统计而非总银币增发 |
| 2026-07-01 | 增强 Albion HTML 连线方向提示 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 按用户反馈“缺少很多箭头信息”，在保留端点 marker 的基础上为每条连线新增中段方向箭头 `edge-arrow`，避免短线、密集线或节点遮挡时看不清流向；测试约束 `edgeMidArrow` 和中段箭头渲染 |
| 2026-07-01 | 恢复函数模块到连线的虚线 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 按用户反馈“函数模块链接的虚线都没了”，定位到 Machinations XML 中存在 Register -> connection 的 State 线，旧解析器只接受 node -> node 导致跳过；解析器改为保留指向连线 ID 的状态线，HTML 渲染通过 `endpointRef/edgeAnchorNode` 将连线端点映射到被引用连线中点；可绘制连线从 109 增加到 119，状态线从 38 增加到 48 |
| 2026-07-01 | 澄清玩家交易套利装备来源 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按用户反馈“市场价差产出从哪来”，将 `1153 商人套利` 改为 `玩家交易套利判断` Gate，公式为 `本地售价 - 外城买入价 - 税费 - 运输风险 > 0`；新增 `T5~T6装备库存/T7~T8装备库存 -> 外城低价库存` 资源线，利润改为 State 统计信号，明确玩家交易套利与黑市 NPC 系统付款分离 |
| 2026-07-01 | 新增金币经济与银币出口检查模块 | `artifacts/machinations/machinations-capture.json`、`tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 同步新版抓取资源，原图更新为 72 节点/124 连线；讨论重绘图新增金币充值购买、玩家金币池、金币交易所、金币换银币统计、月卡/会员消耗、外观/皮肤消耗，并补充快速旅行/传送费、岛屿/建筑维护、自动专精/声望转化三个银币出口检查节点；金币换银币只作为玩家间转移统计，不作为玩家总银币池增发 |
| 2026-07-01 | 修正金币交易所运行语义 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按用户截图反馈“这里运行不对”，定位到金币交易所用 Resource 线连接玩家总银币池/总金币池会错误抽取或回灌总量；将 `金币交易所` 改为 Register，`玩家金币池 -> 金币交易所` 和 `玩家银币池 -> 金币交易所` 改为 State 信号，删除交易所回玩家金币池的资源回流，仅保留充值到金币池、金币 sink、银币出口 Resource |
| 2026-07-01 | 改为金币银币 Converter 兑换模型 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按用户反馈“银币可以买金币、金币也可以买银币，兑换比例不是 1:1 且市价波动”，将 `金币交易所` 改为 Converter，新增 `金币/银币市价` Register；补齐 `玩家金币池 -> 金币交易所 -> 玩家银币池` 与 `玩家银币池 -> 金币交易所 -> 玩家金币池` 双向资源流，示例比例为 `1 金币 = 5000 银币`，并用 State 线将浮动市价接入兑换器 |
| 2026-07-01 | 新增消耗品最小链路模块 | `artifacts/machinations/machinations-capture.json`、`tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按用户确认“改”，同步新版抓取后原图为 87 节点/143 连线；在讨论重绘图中仅局部新增 `农产/草药原料池 -> 烹饪/炼金制作 -> 食物/药水库存 -> 消耗品使用 -> 消耗品消耗`，并用 PvP、PvE、采集行为 State 线触发消耗品使用，用市场价格信号反馈制作，不重排原图、不把消耗品混入装备池 |
| 2026-07-01 | 清理重复金币模块并补消耗品市场循环 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按用户反馈“重绘图里面有残留的金币图没删除干净，消耗品也应该进入市场循环”，删除上一轮额外新增的 `redraw_gold_*` 重复金币模块，保留原图自带金币链路；将消耗品改为 `烹饪/炼金制作 -> 食物/药水交易行库存 -> 玩家携带消耗品 -> 消耗品使用 -> 消耗品消耗`，并增加 `玩家携带消耗品 -> 食物/药水交易行库存` 的未使用转卖回流 |
| 2026-07-02 | 实际更新交易行需求触发与消耗品比例 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 按用户反馈“并没有更新图”，补 `玩家买单/购买需求` Register，并用 State 线从 `玩家银币池` 表达购买力、从买单节点触发 `交易行成交出库`；修正消耗品分流为 `玩家携带消耗品 -> 消耗品使用` 80%、`玩家携带消耗品 -> 食物/药水交易行库存` 20%，进入 `消耗品使用` 后再以 `1` 全部进入 Drain，避免 80% 被重复扣成 64% |
| 2026-07-02 | 适配新版 Machinations 抓取图 | `artifacts/machinations/machinations-capture.json`、`tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`artifacts/machinations/albion-redraw-line-annotations.md`、`session/session.md` | 用户重新抓取最新数据后，覆盖下载目录里的新版 `machinations-capture.json`，原图更新为 108 节点/179 连线；新版原图已自带消耗品原材料、精炼、制造、库存、交易行库存、交易、黑市收购和消耗品订单税，因此删除旧的额外消耗品局部模块，改为复用原图 `消耗品库存 -> 消耗品流向` 并将其改为 20%，新增 `消耗品库存 -> 消耗品使用消耗` 80% 作为主要消耗出口 |
| 2026-07-02 | 增加画布全屏查看模式 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 按用户要求增加节点图全屏查看模式，在工具栏加入 `全屏查看/退出全屏` 按钮，让 `.stage` 画布区域进入浏览器 Fullscreen API；保留当前原图/重绘图、缩放、标签显隐和拖动画布状态，并提供 `stage-fullscreen` CSS fallback |
| 2026-07-02 | 封装 Machinations 抓取脚本教程 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 按用户要求把 `browser_capture_snippet.js` 嵌入预览页，工具栏新增 `抓取数据` 按钮；点击后弹出教程：切换到 Machinations 页签、F12 打开 Console、粘贴脚本、回车下载 `machinations-capture.json`。弹窗不展示脚本源码，只提供一键复制按钮，优先使用 Clipboard API，失败时用隐藏 textarea 兜底 |
| 2026-07-02 | 隐藏连线资源类型原始标识 | `tools/machinations/update_machinations_preview.py`、`tools/machinations/test_update_machinations_preview.py`、`artifacts/machinations/albion-machinations-raw-coordinate.html`、`session/session.md` | 按用户截图反馈连线标签出现 `Graphite` 和 UUID 等颜色/资源标识导致可读性差；保留 `edge.resource` 原始字段用于数据完整性，但渲染连线标签时只显示备注与公式，不再拼接 `resource` 字段，避免颜色标识乱码出现在图上 |
| 2026-07-13 | 新增游戏前期体验拆解 Skill | `.cursor/skills/game-early-experience-breakdown/`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md` | 按固定渐进时间粒度切分游戏录屏，以统一 `analysis.json` 生成七维体验拆解、可移动 HTML 查看器包和参考格式飞书新页签；剧情轴关联高潮、低谷、心流高点与证据，飞书写回执行 preflight、回读和导出样式复核 |
| 2026-07-13 | 修复游戏前期体验拆解真实契约阻塞 | `.cursor/skills/game-early-experience-breakdown/`、`README.md`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md` | 飞书创建改为仅传标题并按需扩容，字号改为 pt 字符串，后续失败自动清理新页签；分析模型升级为结构化事实/推断、闭集剧情/心流枚举和严格证据/阶段校验，HTML 增加图片魔数与加载失败提示 |
| 2026-07-14 | 精简游戏体验拆解飞书术语与表达 | `.cursor/skills/game-early-experience-breakdown/`、飞书 `D7cQ` 页签、`session/session.md` | 对照 `ai学习` 页签重定义七维表达：任务链只写主要任务，核心循环写系统教学，渐进/地图/经济分别聚焦系统解锁、地图解锁与等级战力主城成长，剧情轴只写剧情内容及目的；飞书允许无信息单元格空置并移除事实/推断及“高潮/低谷：无”等冗余说明 |
| 2026-07-14 | 修正寒霜地图层级与比尔死亡剧情 | `.cursor/skills/game-early-experience-breakdown/`、`mistakes/game-early-experience-map-story-evidence.md`、飞书 `D7cQ` 页签、`session/session.md` | 按功能边界将地图顺序修正为 X玩法低镜头锁定区域、X玩法全局区域、主城全区域、SLG大地图；补回 02:18–02:36 比尔去世、墓前送别和遗留避难所图纸，将其记录为前期剧情高点，并规定关键过场必须查看完整片段与连续字幕 |
| 2026-07-14 | 补充寒霜核心建筑等级并同步 HTML | `.cursor/skills/game-early-experience-breakdown/`、飞书 `D7cQ` 页签、`artifacts/frost-early-experience/viewer/`、`session/session.md` | 经济体验补充可直接辨识的大熔炉 Lv.1、Lv.3、Lv.4、Lv.5、Lv.6 里程碑，移除未验证的主城等级；规定升级条件不等于当前等级，并用同一终版分析 JSON 重建本地 HTML 查看器 |
| 2026-07-14 | 精简寒霜 HTML 时间轴查看器 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/frost-early-experience/viewer/`、`session/session.md` | 将七条横向泳道合并为单一全宽总览时间轴，点击时间片后用七维选项卡查看精简描述；页面只保留截图、置信度、维度描述和非空待确认项，高潮/低谷/心流保留为时间轴外部标识，并加入阶段跳转及上一片/下一片导航 |
| 2026-07-14 | 优化寒霜截图轮播并修正无效主图 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/frost-early-experience/viewer/`、`session/session.md` | 图片区改为当前图居中、前后图侧后方虚化的焦点轮播，支持按钮、圆点、键盘、滑动和全屏放大；复核全部主图后，将 02:30 纯黑过场替换为 02:25 比尔墓前送别，将 26:30 白雾过场替换为 26:35 灯塔建设画面，并规定中点无信息时用 `midpoint_uninformative` 记录临近有效帧 |
| 2026-07-14 | 新增七维全局情绪曲线 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/frost-early-experience/viewer/`、`docs/superpowers/specs/2026-07-14-game-early-experience-emotion-curve-design.md`、`session/requirements/game-early-experience-breakdown.md` | 七维按现有时间片记录 -5～+5 情绪贡献，使用固定可配置权重计算综合值；HTML 新增本地 SVG 综合/分项曲线、图例开关、提示、时间片联动和算法说明，本轮不修改飞书页签结构 |
| 2026-07-14 | 将七维加权曲线改为人工情绪/体验双曲线 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/frost-early-experience/viewer/`、`docs/superpowers/specs/2026-07-14-game-early-experience-dual-curves-design.md`、`session/requirements/game-early-experience-breakdown.md` | 旧综合线无法区分剧情情绪高点与玩法心流，现改为0～5剧情情绪强度和0～5玩法体验强度同图叠加，并增加3节点体验趋势、情绪方向、四项体验评分依据及上升/持平/下降结论；飞书结构保持不变 |
| 2026-07-14 | 修正情绪压力评分并扩大曲线交互范围 | `.cursor/skills/game-early-experience-breakdown/`、`.cursor/tmp/frost-breakdown/analysis.final.validated.json`、`artifacts/frost-early-experience/viewer/`、`mistakes/game-early-experience-emotion-pressure-omission.md`、`session/requirements/game-early-experience-breakdown.md` | 情绪曲线改为剧情70%主体、其他刺激30%辅助的结构化子分，补入暴风雪倒计时、极端低温、战斗和成长反馈；寒霜28片全部重评，桌面图框扩大到480～600px，每个时间片增加覆盖绘图区全高的预览/点击命中带；飞书未修改 |
| 2026-07-14 | 移除曲线常驻选中框并放开悬浮说明边界 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/frost-early-experience/viewer/`、`session/requirements/game-early-experience-breakdown.md` | 时间片选中后不再持续显示框线与引导线，仅悬停或键盘聚焦时临时高亮；桌面 Tooltip 允许超出曲线图框显示，避免长文本被裁切，移动端仍固定在视口底部 |
| 2026-07-14 | 设计并规划游戏前期体验全局 LOOP 流程 | `docs/superpowers/specs/2026-07-14-game-early-experience-global-loop-flow-design.md`、`docs/superpowers/plans/2026-07-14-game-early-experience-global-loop-flow.md`、`session/session.md` | 确认 HTML 最后新增全局 LOOP 流程，以动机、行为、奖励和下一动机表达聚落建设、战斗远征、英雄养成三个闭环；章节按实际情况可有可无，P8 主城解锁为主体终点，SLG 大地图仅作图外出口；实施计划按契约、渲染、真实数据、文档与验收拆分，飞书不修改 |
| 2026-07-14 | 实现寒霜全局 LOOP 流程 | `.cursor/skills/game-early-experience-breakdown/`、`.cursor/tmp/frost-breakdown/analysis.final.validated.json`、`artifacts/frost-early-experience/viewer/`、`session/requirements/game-early-experience-breakdown.md` | HTML 详情后新增页面末尾全局流程，展示聚落建设、战斗远征、英雄养成三个独立色块闭环及9条主推进/回流/条件关系；节点支持证据悬浮、筛选禁用和详情跳转，P8为主体终点、P9为图外出口；补齐XSS转义、严格图契约、移动端方向标签与直接证据，飞书未修改 |
| 2026-07-14 | 重设计为小 LOOP 串大 LOOP | `docs/superpowers/specs/2026-07-14-game-early-experience-hierarchical-loop-flow-design.md`、`session/session.md` | 复查参考图后确认原三个系统级四格卡颗粒度过大；新方案按真实时间展开16个主体小LOOP，每个直接展示动机、行为、奖励和下一动机，并用可中断的分段背景带归入聚落建设、战斗远征、英雄成长三个大LOOP，跨系统影响连接具体奖励与动机节点 |
| 2026-07-14 | 实现寒霜分层小 LOOP 主链 | `.cursor/skills/game-early-experience-breakdown/`、`.cursor/tmp/frost-breakdown/analysis.final.validated.json`、`artifacts/frost-early-experience/viewer/`、`docs/superpowers/plans/2026-07-14-game-early-experience-hierarchical-loop-flow.md`、`session/requirements/game-early-experience-breakdown.md` | 将三个巨型闭环迁移为16个可观察小闭环（聚落11、远征3、英雄2），按真实时间建立主链；大LOOP改用可中断分段背景带和同色回流线，跨环关系从具体奖励/下一动机连接到目标动机，图例只淡化不重排；飞书未修改 |
| 2026-07-14 | 增加小 LOOP 去重统计与详情定位 | `.cursor/skills/game-early-experience-breakdown/`、`.cursor/tmp/frost-breakdown/analysis.final.validated.json`、`artifacts/frost-early-experience/viewer/`、`docs/superpowers/specs/2026-07-14-game-early-experience-loop-navigation-statistics-design.md`、`docs/superpowers/plans/2026-07-14-game-early-experience-loop-navigation-statistics.md`、`session/requirements/game-early-experience-breakdown.md` | 用显式 `loop_family_id` 将寒霜17个事件级小LOOP归为6类，展示出现和强化次数；拆开建筑生产与临时供暖强化，详情增加全部关联LOOP标签定位与短暂高亮，LOOP悬浮窗从DOM、JS和CSS完整移除；飞书未修改 |
| 2026-07-14 | 完成三冰拆解并隔离多游戏数据集 | `.cursor/skills/game-early-experience-breakdown/`、`.cursor/tmp/sanbing-breakdown/analysis.validated.json`、`artifacts/frost-early-experience/viewer/`、`artifacts/sanbing-early-experience/viewer/`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md` | 完成《三国：冰河时代》43:26录屏的33片七维、双曲线和13个事件级小LOOP分析；以36:00世界坐标、行军队列和流寇目标确认SLG大地图入口；查看器改为 `data/frost.json`/`data/sanbing.json` 与独立截图目录，新 dataset-id 构建保留已有数据集，飞书未修改 |
| 2026-07-15 | 修复三冰秒级死亡剧情漏判 | `.cursor/skills/game-early-experience-breakdown/`、`.cursor/tmp/sanbing-breakdown/analysis.validated.json`、`artifacts/sanbing-early-experience/viewer/`、`mistakes/game-early-experience-minute-sampling-missed-death.md`、`docs/superpowers/specs/2026-07-15-game-early-experience-second-level-review-design.md`、`docs/superpowers/plans/2026-07-15-game-early-experience-second-level-review.md`、`session/requirements/game-early-experience-breakdown.md` | 复核07:45–08:00后确认07:54母亲因饥饿、严寒与暴风雪去世，补为剧情与情绪大高潮并将剧情分修正为5；根因是将分钟展示粒度误作分析粒度，现改为前10分钟逐秒、10–20分钟每5秒、20分钟后每10秒审阅，页面仍按原时间片展示 |
| 2026-07-15 | 统一前期拆解查看入口 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/early-experience/viewer/`、`docs/superpowers/specs/2026-07-15-early-experience-shared-viewer-design.md`、`docs/superpowers/plans/2026-07-15-early-experience-shared-viewer.md`、`session/requirements/game-early-experience-breakdown.md` | 构建器新增 `data/datasets.json` 与显示名维护；同一 index 在标题区切换寒霜/三冰并保持数据和截图隔离；删除无效关键词筛选，保留阶段和关键节点筛选 |
| 2026-07-15 | 完成 Dark War 三段录屏拆解并复查寒霜颗粒度 | `.cursor/tmp/dark-war-breakdown/`、`artifacts/early-experience/viewer/`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md` | 寒霜历史产物确认仅有每分钟内约10秒间隔抽样且无密集审阅点；Dark War 三段录屏按顺序串为61:35全局时间线，完成970个密集审阅点、37片七维/双曲线和16个事件级小LOOP，接入统一查看器并用无头浏览器验证寒霜、三冰、Dark War下拉切换；06–08分钟死亡事件确认为负向高潮，55–56分钟高张力剧情保留待确认，飞书未写入 |
| 2026-07-15 | 重做寒霜密集审阅并补齐三项飞书交付 | `.cursor/skills/game-early-experience-breakdown/`、`.cursor/tmp/frost-breakdown/`、`artifacts/early-experience/viewer/`、`mistakes/feishu-cli-unicode-values-and-row-height-drift.md`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md`、飞书 `3cKQWQ`/`pnpIs` | 寒霜按前10分钟逐秒、10–20分钟每5秒、20分钟后每10秒生成并查看765个分析点，修正死亡/图纸边界、首次远征、英雄揭示、战斗结算、建造队列付费摩擦及SLG大地图持续范围并重建统一查看器；补建“三冰拆解”和“Dark War拆解”飞书页签并通过回读、合并与xlsx复核；Windows中文写入迁移到`+cells-set @./relative-file`，失败页签均事务清理 |
| 2026-07-15 | 修正 Dark War 大地图边界与背景设定误判 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/early-experience/viewer/`、`mistakes/game-early-experience-minute-sampling-missed-death.md`、`session/requirements/game-early-experience-breakdown.md` | 按玩家回看将约47:00跟随雷达热气球进入SLG大地图设为精确时间轴里程碑，43:30–44:06仅作前置引导；逐2秒复核55:10–55:42后确认是角色对话、背景设定卡与英雄解锁，撤销“跪倒/第二叙事高潮”及对应高情绪分；LOOP主体收口到大地图入口前 |
| 2026-07-15 | 补齐大地图节点并纠正寒霜趋势权重 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/early-experience/viewer/`、`mistakes/game-early-experience-slice-weighted-trend-flattening.md`、`session/requirements/game-early-experience-breakdown.md` | 寒霜25:10、三冰36:00补入可点击SLG大地图时间轴标记；复算确认寒霜全时间片回归由重整前约+1.21降至+0.03，原因是长经营低谷与返城尾段获得过多切片权重；保留实际分数，宏观趋势改为阶段平均分等权回归 |
| 2026-07-15 | 将体验回归终点统一到大地图入口 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/early-experience/viewer/index.html`、`mistakes/game-early-experience-slice-weighted-trend-flattening.md` | 三项拆解的宏观体验趋势统一统计到首次进入SLG大地图并包含入口时间片；入口后的实际曲线继续展示但趋势线停止，Dark War由全程阶段回归约+0.18恢复为入口前约+1.46 |
| 2026-07-15 | 完成 AOO 与 Beboo 前期体验拆解 | `artifacts/early-experience/work/aoo/`、`artifacts/early-experience/work/beboo/`、`artifacts/early-experience/viewer/`、`session/requirements/game-early-experience-breakdown.md`、飞书 `2PmFgY` | AOO 与 Beboo 分别按793/1039个密集审阅点完成31/38片七维、双曲线和事件级LOOP分析并用独立数据库/截图目录接入统一查看器；Beboo按自身开放岛屿交互证据将22:17标为非传统SLG大地图入口，飞书页签已通过回读、合并与xlsx复核；AOO无可靠大地图证据且飞书同名页签冲突，未静默覆盖 |
| 2026-07-16 | 复核 AOO/Beboo 截图、地图与 CG 边界 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/early-experience/work/aoo/`、`artifacts/early-experience/work/beboo/`、`artifacts/early-experience/viewer/`、`session/requirements/game-early-experience-breakdown.md` | AOO 将密集审阅结果补为47张关键证据图，确认28:58.5进入SLG世界大地图并设置趋势终点；Beboo将22:17由`slg_entry`纠正为普通`map_entry`，趋势恢复覆盖完整73:03录屏；按用户口径仅保留00:44.5开场CG结束点，不标记后续剧情演出结束；数据模型与查看器测试约束只有`slg_entry`可截断趋势 |
| 2026-07-16 | 设计体验强度渐进期待与重复衰减 | `docs/superpowers/specs/2026-07-16-experience-repetition-decay-design.md`、`session/session.md` | 保留情绪曲线和原始即时评分；蓝色体验实际强度改用“即时分+渐进期待-重复疲劳”的有效分，趋势基于有效分回归；重复衰减仅在严格晚于20分钟且同类LOOP超过5次时生效；先用寒霜、三冰、Dark War约束趋势偏移，再锁定参数盲算AOO/Beboo |
| 2026-07-16 | 完成体验重复衰减 AOO/Beboo 盲测 | `.cursor/tmp/experience-curve-context/`、`artifacts/early-experience/work/aoo/`、`artifacts/early-experience/work/beboo/`、`artifacts/early-experience/viewer/`、`.superpowers/sdd/task-5-report.md`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md` | 锁定参数哈希前后一致且未重新校准；AOO 新 delta 为 -0.389849；Beboo 后段经两段独立视觉复核，30–37片基础分与依据改为可见事实，34片撤销假 break，35片工作台制造与派遣采矿改为真实 partial break，Beboo 新 delta 为 -0.348766；两款方向均为持平。参数、AOO、三款基准和全部情绪数组不变；仅重建本地统一 viewer，未运行 git、未 push、未发布 Pages或复制到 early_stage clone |
| 2026-07-16 | 完成 Experience Repetition Decay 最终审查修复 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/early-experience/work/`、`artifacts/early-experience/viewer/`、`.superpowers/sdd/final-fix-report.md`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md` | 校准损失补齐标准化保守先验正则并锁定 `0.6/0.2/1.2/2`；空 LOOP family、派生值小容差、Viewer 真实回归终点和 repetition variation/reason Tooltip 均完成 TDD。五款最终 delta 为 `+1.246018/+1.395036/+1.503866/-0.360943/-0.710430`；Beboo 30–37 基础分与全部 emotion 保持不变，本地 viewer 已重建，Pages 未发布，未运行 git。 |
| 2026-07-17 | 完成 Last War 拆解、飞书页签与 Pages 发布 | `.cursor/skills/game-early-experience-breakdown/`、`artifacts/early-experience/work/last-war/`、`artifacts/early-experience/viewer/`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md`、飞书 `48JcpG` | 43:40.1 录屏完成33片、99张证据图与32个事件级小LOOP；排除首尾 iOS 控制中心录制干扰，19:59.25 以战区编号、关系图例和多类世界节点确认为唯一SLG大地图入口；飞书写回修正100px高文本行的导出换算并通过内容/合并/xlsx复核；统一 Viewer 提交 `3781d31` 后经 GitHub Pages 部署及线上数据、入口标记、证据图验证 |
| 2026-07-21 | 补同步 AOO 飞书拆解页签 | `artifacts/early-experience/work/aoo/analysis.json`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md`、飞书 `1JDmda` | 复核旧 `AOO拆解` sheet `ScS470` 的 `A1:T200` 全表200行均为空且无合并，清理空占位页签后用同一份已校验事实源重新创建31时间片正式页签；内容回读、动态合并及 xlsx 标题、颜色、字号、列宽、行高与长文本检查全部通过 |
| 2026-07-21 | 补同步 Narco Empire 飞书拆解页签 | `artifacts/early-experience/work/narco-empire/analysis.json`、`session/requirements/game-early-experience-breakdown.md`、`session/session.md`、飞书 `242cVi` | 用本地已校验的60:00.1录屏事实源创建37时间片正式页签，保持53:19.5正式SLG世界入口与统一Viewer一致；内容回读、动态合并及xlsx标题、颜色、字号、列宽、行高和长文本检查全部通过 |

## 提交总账
- 体验曲线校准与盲测总账持续记录在本文件中。
- 若后续接入 git，需将提交记录与本节保持一致，确保文档账本与代码状态可对齐。

## 下一步
0. 已将用户提供的 Dobe 语言包 Devkey 规范附件原文保存至 `docs/devkey_spec.md`（来源版本 revision `1229`，与附件 SHA-256 校验一致）；作为后续键值生成 / 校验 Skill 的本地规范资料。
0. 已接入公司 GitLab Skill 仓库远端：`company` → `https://clientgit.legoutech.cn/sysgroup/sys_workspace.git`。后续下载 Skill 需先核对目标路径、分支与覆盖范围；每次上传 Skill 前必须由用户明确选择上传到个人 GitHub（`origin`）或公司 GitLab（`company`）。当前环境未登录公司 GitLab，因此尚未拉取或推送公司内容。
0. 已新增“武侯遗志”策划参考速览：`artifacts/game-reference-wuhou-yizhi/index.html`，并在个人 Codex Skills 目录初始化 `game-reference-briefing`；采用官方宣传图和“原创机制示意图（非官方）”解释双阶逐鹿流程。2026-08-04 补全赛季成长线：前 6 日双轮三选一 / 6 槽逐日开放、第 7 日起单轮经营、珍宝点与奇珍宝箱、开服第 6 日首批星命图以及中后期按霸业展开的队伍重构；补充九伐中原进入与迁城时间线、公开资料未覆盖的地图连通 / 支援 / 天水物理入口边界，以及阶段一四盟合围与阶段二非正式 4v2 的规则化推演；将通用游戏截图替换为官方「武侯遗志」专题页赛季沙盘结构图，明确其能说明战区关系但不能证明逐格连通与即时直援；所有规则信息链接到页面末尾参考区。
1. 补充历史样例表与 key 规则文档，替换默认模板流程。
2. 用高清局部图或拆分图再次测试，验证弹窗正文与中文文案识别质量。
3. 若要继续飞书目录自动化，补齐 `drive:drive` 或 `space:folder:create` 权限后重新授权。
4. 用真实飞书策划案链接验证 `planning-analytics-tracking` 的读取、埋点生成与文档写回。
5. 用真实飞书策划案链接继续验证 `planning-audio-requirements` 的音乐判定边界、音效判定边界、复合功能拆分、配音需求抽取和样式参考说明。
6. 用真实 ROK 策划案验证 `planning-announcement-requirements` 的术语库读取、公告规模判断、代表截图选择和公告内容表写入流程。

## 2026-10-15｜WOS 经济、社交与商业化生态拆解
- 已读取 Workbencch 当前 bootstrap、项目规则与相关 mistakes，记录本次规则同步。主分析规范按用户更正采用 Dobe `core-design-thinking-spec.md` v1.7，不以 CP 文档结构规范为主。
- 交付 `artifacts/wos-ecosystem-analysis/index.html`：20 章、27 个公开来源、72 行设计变量、4 张内嵌官方图，支持搜索、章节导航、变量展开与收入机制推演。
- 覆盖用户要求的前期、买量承接、经济、联盟内外社交、地图、周期、生态位、普通玩家收入与超 R 释放。事实／推断／待验分开，未虚构实机、后台数值或当前全服健康程度。
- 静态锚点／编码与桌面、手机、横屏浏览器检查通过；收入模拟、搜索与展开交互通过，无浏览器 warning/error。打印按钮未执行 PDF 导出。
- 来源可达性与失败原因保留于 validation.json；23 项直接 HTTP 200、2 项证书问题、2 项403；未绕过安全校验。详见 `session/requirements/wos-ecosystem-analysis.md`。
- 未提交、推送或发布。用户既有未提交文件保留。

## 2026-10-15｜WOS 四主轴重构
- 根据用户对黑话、缺图、重复套表和分类的反馈，按其明确指定的经济、社交、渐进、商业化重新组织全文；主规范继续为 Dobe core-design-thinking-spec.md，作为推理检查而非逐段模板。
- 更新 artifacts/wos-ecosystem-analysis/index.html，旧版归档 archive/index-v1.html，当前生成器 build_report_v2.py。加入 10 幅具体机制图与资源分配交互；变量收敛为 5 项，保留 27 个来源与事实边界。
- 已完成编辑复核和桌面／手机／横屏验收，搜索与模拟通过，无控制台错误；未执行实机、PDF 导出、推送或公共部署。需求记录与 mistakes/game-analysis-framework-overload.md 已更新。

## 2026-11-05｜Dobe 章节体数据打点需求
- 读取飞书「详细方案」及 9 张内嵌图，对照任务配置 ID，生成 docs/Dobe-章节体_数据打点需求.xlsx。已回读工作簿并复查总览、字段明细、待确认项的渲染；飞书仅只读。

## 2026-11-06｜安装 LG AI 插件市场
- 已从公司 GitLab 添加 Codex 用户级市场 lg-ai-plugins（LG AI 插件）。通过市场列表及插件列表回读确认，共 20 个可选插件，本次仅添加市场。

## 2026-11-06｜章节体数据打点写回飞书
- 在原工作簿新增「数据打点」页签（x8oym2），回读并与审阅稿逐格对照 A1:E68，导出核对 48 处合并、标题配色和行列尺寸。

## 2026-11-06｜章节体数据打点模板纠正
- 以 2026-05-20 修正的联盟「数据打点」lpViU 为同类样表，回读实际样式；已原位修正章节体 x8oym2，并同步本地 Excel。核对 84 行、15 处合并、六列列宽、逐行配色/字型/对齐和行高。
- 旧版仅对照自制 Excel，未对照既有样表。专用模板优先；通用特别流程负责写入与导出验收。

## 2026-11-06｜将打点样表核对写入现有 Skill
- 在必读前置、飞书页签写回和导出复查中明确模板来源、六列布局和按行类型比对的要求，沿用既有格式。已回读规则并检查变更；未向远端推送。
- 按用户后续要求安装市场内全部 20 个插件，逐项回读均为 installed, enabled。另在 cousin 项目目录核对用户级 LeClick AIGC 生图插件已启用，本次未发起生图任务。

## 2026-11-06｜打点样表格式自动核验
- 在 planning-analytics-tracking 增加只读六列事件样表校验脚本并接入写回验收。实测联盟原样表对章节体旧导出返回 1，对修正版导出返回 0；内容和实际文字显示仍需独立复查。

## 2026-11-06｜章节体打点按三个功能块重排
- 按用户确认的预览，仅在章节体原页签 x8oym2 实施：第 22、40、50 行分别为客户端展示与点击、任务与章节奖励状态、实际到账；块内采用白底加粗步骤标签，保留六列字段明细及既有日志来源。已回读并重新导出，验证字段和原页签其余内容、三处主黄、合并、行高及三个功能块的渲染。已同步本地 Excel。

## 2026-11-06｜精简章节体打点备注
- 根据截图重写首章引导、界面展示、点击与任务状态字段说明，删除独立奖励流水和对账指标，保留任务领奖、章节领奖、转章及结算信号待确认项。线上与导出件逐格核对 58 行、两个功能分组和调整行高，已同步本地 Excel。

## 2026-11-06｜城内随机事件数据打点
- 原工作簿 FkbdsLApWhdcyatvxWfczWzanPf 新增「数据打点」rJLQFz；据详细方案、6 张内嵌图与事件汇总中的功能列，覆盖一日版本直接领奖和对话选择。按点位出现与玩家处理分组，等待、选择、完成以同次实例串联。线上回读及导出复查 49 行、37 处合并和两个功能块的渲染，本地副本位于 docs/Dobe-城内随机事件_数据打点需求.xlsx。

## 2026-11-06｜城内随机事件打点关联实时 GDData
- 只读核对 CityEvent_Interaction、EventOption、两个触发表与 GDConst_Int，在 rJLQFz 修正事件编号、按钮和结果行的区分、刷新参数，新增八行配置对照。已从飞书回读与导出复查并同步本地 Excel。打点 Skill 增加 Dobe 配置字段的只读核对规则。

## 2026-11-06｜章节体打点需求取数口径复审
- 对照实时 GDData 的章节、任务、任务包和条件字段，并核对本地协议与前置显示规格。按实际下发任务定义统计范围，区分界面开放、任务状态和章节结算；表名与字段名写在对应指标旁。原飞书 x8oym2 修改 33 个单元格，回读并导出核验，保持两块分组并更新本地 Excel。首章引导日志映射与整章可领奖起点仍需联调。

## 2026-11-06｜随机事件打点需求精简
- 原页签 rJLQFz 从 64 行精简到 35 行；删除逐 ID 的配置清单和重复步骤、公式说明。按回访、气泡参与、选择和完成复审，保留事件/实例/步骤共用字段及每块必需的点位或选项字段，在使用处标注 GDData 来源。已在线回读、导出核对两块排版并同步本地工作簿。

- 2026-11-06 云表《DOBE-打工仔》新增「数据打点」bA9bXh，核对收服、四种派遣和属性查看的界面、协议及 GDData 取数。在线复核 44 行、31 个合并范围及行列尺寸。整簿 XLSX 导出失败，单页 CSV 导出成功，依此生成并校验本地 Excel。
- 2026-11-06 章节体「数据打点」客户端段 G23:H33 已嵌入详细方案的五张界面参考图。校验云端单元格、导出图片锚点并同步单页 Excel。

- 2026-11-10 更新项目打点 Skill，校验分享包哈希、入口及脚本帮助。按新版重新生成章节体原数据打点页 x8oym2，在线回读与导出复查通过，53 行、3 个功能块、7 处原案配图，已同步本地 Excel。

- 2026-11-12 为帮派树 XDBMs2LLnhcjB1tTWZ5c570fnbd 创建数据打点页 CtZPMo，52 行、晋升与收服两组、9处原案配图。只读核对 GDData 与协议，记录声望差值口径、缺失交互引用与日志关联键待确认。已在线回读、导出校验并同步本地 Excel。按用户更正恢复项目橙黄色配色，已同步 Skill 入口与 format.md。

- 2026-11-12 按用户提供的帮派树正式假图裁切 10 张界面图，替换原数据打点页 CtZPMo 配图；补充经验来源弹窗及逐行前往取数，修正档案条件展示与已收服状态说明。保留橙黄色配色及晋升、收服两组结构；来源目标和配置表尚待接入确认。线上回读核验 56 行、合并与尺寸，导出逐格、图片哈希和主题色校验通过；完成四段渲染检查，调整第 21 行以完整显示文字，同步本地 Excel 并核对哈希。裁图与验证材料：C:/Users/liuweichen/AppData/Local/Temp/clubtree_formal_1112。

## 2026-11-25｜保存飞书缺陷流程与准备批量 Git 同步
- 完整读取当前 bootstrap spec、rules/rules.md，并检索 mistakes；现有规则体系无需覆盖，已完成本次规范同步核对。
- 将用户提供的 lark-project-skill.zip 原样保存至 .cursor/skills/lark-project/，包含 GUIDE.md、README.md、SKILL.md；逐文件 SHA-256 与 ZIP 内原始字节比对通过。
- 附件中的流程作为保存的资料，不视为本次创建飞书缺陷的指令；本次未执行建单或登录操作。
- 批量同步范围为当前仓库未被 .gitignore 排除的已有修改和新增文件，保留既有设计内容；准备清单位于 session/requirements/git-sync-2026-11-25-files.txt。
- 初步清点约 6725 个文件、1043.75 MiB（含生成素材与发布副本）；未强制加入已忽略的 Office 文件、凭据、缓存或工作树。
- 依项目规则“任何向远端上传 Skill 的动作……均须在执行前向用户明确确认目标：个人或公司”，等待目标选择后提交、推送并核验远端。当前尚未上传。

- 用户已明确确认本次上传到个人 GitHub（origin）；已 fetch 核对 main 仅领先远端 2 个既有提交、无远端新增提交。本次文本凭据特征扫描未发现匹配，无单文件达到 100 MiB；按现有 .gitignore 批量归档，随后推送 origin/main 并核对提交哈希。

## 2026-11-26｜Dobe 帮派树音频需求草稿
- 按 planning-audio-requirements 读取线上 revision 3957 的详细方案、文案需求与战斗关卡需求，并读取详细方案关键图片，覆盖 11 月 25 日英雄等级上限新增说明。
- 草稿保存：session/requirements/20261126-dobe-clubtree-audio.md；包含 3 个音乐评估项、8 个音效功能块、3 类待补台词的配音范围及对应原图。
- 未写回飞书、未登记 Base。叙事文件、首次收服 FTE 台词及最终动画时间轴仍待补齐。


- 2026-11-26 用户确认输出后，新增原表音频需求页签 EYyHA7，共 253 行、17 处浮动图片；全文回读与导出值、合并、大标题 36 号、深灰底白字、全部行高及图片数量校验通过。URL：https://t6bdpf8yjg.feishu.cn/sheets/XDBMs2LLnhcjB1tTWZ5c570fnbd?sheet=EYyHA7。未登记需求 Base；台词等待确认内容保留。
- 本次 CLI 行高导出值约为输入值 × 0.595238，按实测补偿后导出复核通过；rows-resize 每批最多 100 个映射项，已分批处理。


## 2026-11-26｜Dobe 章节体音频需求
- 读取原表 revision 1215 的详细方案、叙事需求和用户指定任务页，并读取详细方案关键图片。叙事页明确旧任务文本不采用；未发现明确发声台词，不生成空配音表。
- 沿用用户已确认的生成写回流程，新增音频需求页签 8srQFR，共 170 行，1 个音乐评估项、7 个音效功能块、10 处配图。全文回读及导出内容、合并、标题字号、分区颜色、全部行高与图片数量通过。
- 链接：https://t6bdpf8yjg.feishu.cn/sheets/YBqHsTYOGhEpLRtnE9DcgzZwnPg?sheet=8srQFR。未修改原方案与配置，未登记 Base。
- 文稿及校验：session/requirements/20261126-dobe-chapter-audio.md、20261126-dobe-chapter-audio-verify.json。


## 2026-11-26｜Dobe 城内随机事件音频需求
- 读取线上 revision 1161 的详细方案、事件汇总及用户指定叙事页，并查看功能图与叙事参考图。交付切图仅取详细方案；竞品／占位文本不作为正式台词。
- 新增音频需求页签 MHipQl，共 175 行，2 个音乐评估项、6 个音效功能块、4 类配音待补范围及 10 处配图。模拟小人加入按原方案作为预留，不列当前制作。
- 全文回读及导出内容、合并、36 号标题、分区字色、全部行高及图片数量校验通过。事件 ID 重复、选项差异、台词与投放范围列为待确认；未改原表配置，未登记 Base。
- 链接：https://t6bdpf8yjg.feishu.cn/sheets/FkbdsLApWhdcyatvxWfczWzanPf?sheet=MHipQl；文稿及核验记录位于 session/requirements/20261126-dobe-event-audio.md 与 20261126-dobe-event-audio-verify.json。


## 2026-12-01｜策划写作全流程 spec 与统一目录
- 完整读取最新 spec/rules-bootstrap-spec.md、rules/rules.md，检索相关 mistakes；现有规则体系保留，完成本次规范同步核对。
- 新建 spec/planning-writing/README.md 作为调用关系总览；全流程 spec 按用户九阶段编写，包含独立执行、确认节点、产物衔接与全案变更留痕，当前为 v0.1 讨论稿。
- Dobe 三份写作相关 spec 以原样参考快照集中在 references/，保留原项目权威源及项目约束边界。飞书写入规范正文迁入新目录，旧路径保留跳转，更新根 README 与规则入口。
- 需求记录：session/requirements/planning-writing-workflow.md。未修改已有 Skill、业务设计或线上文档，未提交或推送。

## 2026-12-01｜学习 ROK 数独全案并完善写作规范
- 按用户指定飞书工作簿只读学习全部 9 页签，开始/结束 revision 均为 328。已完整获取 CSV/XLSX、31 个图片对象（19 张不重复）和 13 张原页面截图，保存到 docs/planning-writing/case-studies/rok-sudoku-20261201/。
- 全流程 spec 升级 v0.2，增加 detailed-design-writing-spec.md、planning-document-layout-spec.md、planning-analytics-requirements-spec.md，并更新调用总览与样式适用边界。案例研究区分样本事实、通用方法、待完善事项和未核验实现。
- 图册含 44 个图片条目，保留页签/锚点/来源/哈希；导出渲染失真预览移入诊断目录，正式布局证据取真实浏览器截图。
- 未修改线上源文档、业务设计或现有 Skill，未提交/推送。详见 session/requirements/planning-writing-workflow.md。

- 本轮收尾校验：63 处本地 Markdown 链接无失效；图册 44 个图片引用均存在；9 页签全范围读取无截断；31 个图片对象共 19 张唯一原图。18 张失真导出渲染已隔离为诊断材料，正式证据为 13 张原页面截图。校验记录：`docs/planning-writing/case-studies/rok-sudoku-20261201/source/local-validation.json`。

## 2026-12-02｜本地变更批量同步个人 GitHub
- 检查当前 142 个变更文件，共 34.62 MiB；内容为策划写作规范、ROK 数独案例图册、三套 Dobe 音频需求核验记录与配图，以及规则、错题和会话记录更新。
- 已 fetch 核对本地 `main` 与 `origin/main` 无分叉；本轮没有新增或修改 `.cursor/skills`，沿用用户已授权的个人 GitHub `origin` 作为云端目标。
- 常见凭据特征扫描无匹配；最大单文件约 5.4 MiB。JSON 22 份解析通过，案例 Python 脚本语法检查通过；旧飞书规范路径保留迁移入口。
