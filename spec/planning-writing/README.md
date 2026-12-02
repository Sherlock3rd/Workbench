# 策划写作规范总览

本目录是策划写作相关 spec 的统一入口。先按任务选择规范，再读取需要的阶段；不要求每次从头跑全案。

## 规范分工与位置

| 规范 | 职责 | 来源与状态 |
| --- | --- | --- |
| [策划案全流程](planning-writing-workflow-spec.md) | 从 CP / OKR 到总览、拆案、详案、UX、美术、文本、打点、评审修订；定义阶段衔接 | v0.2，已加入真实案例学习；尚未封装成 Skill |
| [详细方案写作步骤](detailed-design-writing-spec.md) | 从目标和职责推到章节、规则、状态、边界、内容验收、配置及图文回填 | v0.1，供阶段 1–6 与评审调用 |
| [格式与布局](planning-document-layout-spec.md) | 页面层级、规则缩进、矩阵、图文、美术提需与截图证据 | v0.1；蓝灰数独样式仅为案例模板 |
| [打点需求推导与完善](planning-analytics-requirements-spec.md) | 目标、记录粒度、生命周期、复用证据、字段、统计口径和场景验算 | v0.1；与现有打点 Skill 衔接 |
| [核心设计思考](references/core-design-thinking-spec.md) | 体验证据、最小机制模型、关键变量；检查设计是否成立 | Dobe 原规范的参考快照 |
| [CP 文档](references/cp-document-spec.md) | CP 的内容结构、对标与交付要求 | Dobe 原规范的参考快照 |
| [反馈修改](references/feedback-revision-spec.md) | 已有文档的反馈清单、修改边界、源文档与发布版同步 | Dobe 原规范的参考快照 |
| [飞书写入](feishu-document-writing-special-flow-spec.md) | 已获授权的飞书写入、格式检查和回读验收 | Workbencch 原规范迁入；旧位置保留跳转 |

参考快照于 2026-12-01 从 `D:/charlie/Dobe/spec/` 下同名文件原样复制。原项目文件仍是该项目的权威源；快照中的 `rules/`、`brain/`、`knowledge/`、`spec/` 等路径均相对于原 Dobe 项目。快照不意味着将 Dobe 的社交框架、发布风格、术语、Git 流程设成所有项目默认规则。执行 Dobe 任务前应检查原源是否更新；冲突时按当前用户指示及目标项目规则处理。

## 调用关系

```mermaid
flowchart TD
    A[已有 CP 或 OKR] --> W[全流程 spec：识别任务与阶段]
    W --> S1[1 总览]
    C[核心设计思考：体验与机制检查] --> S1
    P[CP 文档：背景、目标、范围与参考] --> S1
    S1 --> G1{总览确认}
    G1 --> S2[2 详案拆分]
    S2 --> S3[3 逐篇文字详案]
    S3 --> S4[4 关键帧盘点与 UX 流程图]
    R[参考、ROK 代码与资产库] --> S4
    S4 --> G2{UX 确认}
    G2 --> S5[5 逐图美术需求]
    S5 --> S6[6 关键帧回流与界面逻辑]
    S6 --> ART[美术制作假图：外部交接]
    ART --> S7[7 逐图文本打标与文本需求]
    S7 --> S8[8 数据打点需求]
    S8 --> S9[9 纪要驱动全案 review 与变更留痕]
    F[反馈修改规范] --> S9
    S9 --> CH[按变更影响回到对应阶段]
```

每一步的输入、输出、完成条件与回退规则见[全流程 spec](planning-writing-workflow-spec.md)。流程箭头表示默认工作顺序，不表示上一步完成后自动获得设计确认或发布授权。任何阶段写飞书时，叠加本目录的飞书写入规范。

专项调用链：全流程 → 阶段 1–3/6 调详细写作步骤 → 输出时调格式布局；阶段 8 调打点推导 → 现有打点 Skill 执行；阶段 9 检查全部已产出的关联文档。配置/数值材料穿插支撑对应详案，不新增第十阶段。

## 已学习案例

[ROK 数独全案学习](../../docs/planning-writing/case-studies/rok-sudoku-20261201/README.md) · [本地截图与原图图册](../../docs/planning-writing/case-studies/rok-sudoku-20261201/gallery.html)。源 revision 328，覆盖 9 页签、31 个内嵌图片对象（19 张不重复）、13 张原页面截图。案例中的投放数值尚为空标题，未见独立文本需求或评审纪要；不把案例当成九阶段全部完成的证明。

## 独立调用与现有能力

| 用户任务 | 读取入口 | 可衔接的能力 |
| --- | --- | --- |
| 写总览、拆详案、写文字详案 | 全流程第 1–3 阶段；涉及 Concept 时读核心设计与 CP 规范 | 目前由流程规范指导，未新增独立 Skill |
| 盘点关键帧、制作 UX 流程图 | 全流程第 4 阶段 | ROK 客户端 / 服务端代码查询按问题域选择；资产库按实际接入能力读取 |
| 写美术需求、回填界面逻辑 | 全流程第 5–6 阶段 | 目前由流程规范指导，未新增独立 Skill |
| 给美术假图打标并生成文本需求 | 全流程第 7 阶段 | [UX 文本需求 Skill](../../.cursor/skills/ux-text-requirements-generator/SKILL.md) |
| 补数据打点 | 全流程第 8 阶段 | [数据打点 Skill](../../.cursor/skills/planning-analytics-tracking/SKILL.md) |
| 按会议纪要修订 | 全流程第 9 阶段及反馈修改规范 | 按来源读取用户提供的纪要或飞书纪要；不默认发送消息或邮件 |

## 目录边界

- 本目录收纳写作流程规范与其直接参考；Skill 实现仍留在 `.cursor/skills/`，业务策划案留在各自项目。
- [规则初始化](../rules-bootstrap-spec.md)、[飞书环境与操作](../feishu-cli-deployment-and-doc-ops-spec.md)属于跨任务基础设施，只从此处引用。
- Machinations 抓取与复原属于工具操作规范，仍留在原位置；需要机制模型校验时按需调用。
- 音频、公告可作为后续扩展能力，本版不擅自插入用户定义的九步主流程。
- 新增写作专项 spec 时，先在此表登记职责、上游输入、下游去向和权威源，避免出现两个同时维护的主规范。
