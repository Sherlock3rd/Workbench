# 飞书项目：创建缺陷与工作项

适用于飞书桌面“项目”入口、`project.feishu.cn` 空间中的缺陷、需求和工作项。此流程通过官方 **Meegle CLI** 执行，普通飞书“任务”的 `lark-cli task` 不能创建项目缺陷。2026-11-03 已完成真实创建、负责人指派、版本关联、字段修正及回读验证。

## 入口与授权

- 用户指定 CLI 时使用 Meegle；其他情况下，已连接的飞书项目命名工具能完整表达操作则优先使用。工具不足时使用已安装的官方 Meegle CLI。
- 先查 `Get-Command meegle*`；不在 PATH 时，可使用已安装 `lg-feishu` 插件公开的 `runtime/windows-amd64/meegle.exe`（其他平台选对应运行时）。从当前插件位置定位，不为了调用 CLI 重装或修改插件。
- `meegle auth status --format json` 检查实际登录状态及 host。普通 `lark-cli` 登录成功不代表 Meegle 已登录；不要读取、复制或回显凭据文件。
- 缺登录时，有插件授权面板则复用面板；直接 CLI 可使用 `meegle auth login --host project.feishu.cn`。非交互环境可能拒绝浏览器回调，此时使用官方 `--device-code` 流程。需要自行打开浏览器时，按 `auth login --help` 的 `--phase init` / `--phase poll` 执行；授权 URL、Device Code 仅在进程内存交接，不写入任务日志。由用户完成授权，再检查 `auth status`。
- 用户已明确要求创建并指派，已构成本次精确范围的授权。先整理内容并 dry-run，不重复索要创建许可；只问无法可靠推断的必填业务信息。认证缺失、人员歧义和新权限需求仍分别处理。
- 沿用 `lark` 的 Run Manifest；请求、回读与脱敏结果保存在当轮 runtime，不进入 Skill 或 Git。

## 解析空间、类型、人员和字段

下例的 `SPACE_KEY`、`TYPE_KEY` 等均取本轮查询结果，不填历史会话的固定 ID。CLI 参数随版本变化，不确定时使用 `--help` 或 `inspect workitem.create`。

```text
meegle project search --project-key 空间名称 --format json
meegle workitem meta-types --project-key SPACE_KEY --format json
meegle user search --project-key SPACE_KEY --user-keys 执行人姓名 --format json
meegle user me --format json
meegle workitem meta-create-fields --project-key SPACE_KEY --work-item-type TYPE_KEY --format json
meegle workitem meta-fields --project-key SPACE_KEY --work-item-type TYPE_KEY --field-keys template --format json
meegle workitem meta-roles --project-key SPACE_KEY --work-item-type TYPE_KEY --format json
```

- 空间、类型和执行人需唯一匹配；用户更正姓名后使用更正值重新解析。未指定或不确定执行人时，先按下节查询功能负责人；查询后仍有同名或职责歧义时再消歧，不自行挑选。
- 显示名“DOBE缺陷管理”属于项目内工作项类型；通过 `meta-types` 确认类型，不根据中文名创建另一份普通任务。
- `meta-create-fields` 返回实际必填项，可能包含模板、描述、报告人、经办人、严重程度、影响版本、所在项目和出现平台。`default_value.value` 可能是 Base64 编码的 JSON；解码后核对，不直接写 Base64。
- `meta-fields` 同时传空间和类型；通过 `field_keys` / `field_query` 取要填的字段及 options，避免只看第一页漏掉自定义字段。角色独立走 `meta-roles`。
- 模板仅有一项时可直接采用；枚举依 `option_name` 匹配 `option_id`。已有合适默认值可沿用，业务信息缺失时不盲取第一项。
- “影响版本”可能关联自定义的“开发版本号管理”类型，并非内置 `version`。从字段的 `related_work_item_info` 确认关联类型，再 `workitem get --name 版本名` 或 MQL 查询并核对类型，取得真实实例 ID。
- 创建飞书缺陷时，用户未指定“影响版本”，默认使用该项目的最新开发版本，无需为缺省版本再次询问；用户明确指定版本时按指定值处理。
- 采用默认最新开发版本或用户要求“最新版本”时，完整读取关联类型的版本集合，再按实际版本规则比较；常规数字点分版本按整数段比较，不能按字符串或截图顺序取最大，也不复用历史运行缓存的版本号。版本流有歧义、没有可用开发版本或无法可靠判定最新版本时再询问；最终交付说明实际关联的版本。
- **平台枚举不可从 key 猜语义。** 实测某空间的 `option_id=server` 显示名是“微信小程序”，不能据此当作服务器端。服务器开发范围写进标题/正文；平台与端分类按实际选项设置。

## 缺陷负责人选择

用户于 2026-11-24 确认以下默认指派规则；用于用户已授权提交的缺陷，不单独触发建单或修改已有缺陷。

1. **明确指定优先。** 用户明确指定负责人或客户端／服务器端时，以用户指定为准，分别保留这两个维度的选择，不用查询结果擅自覆盖。用户说“可能是某某”“不确定是不是某某”属于待核实线索，先查询对应功能；明确指定的姓名无法唯一解析时再询问。
2. **缺省先查功能。** 未指定负责人或人选不确定时，在目标项目的开发管理／需求类型中按功能名称及同义词查询，读取匹配工作项详情和角色。精确名称查不到时用 `workitem query` 的 MQL `LIKE '%关键词%'` 搜索；按本轮 `--help` 使用语法、处理分页，再以工作项 ID 回读。优先匹配负责该系统整体开发的工作项；不因另一条 POLISH、阶段任务或缺陷更新更晚，就把其负责人当成整个功能负责人。只有本次问题明确属于该专项范围时才采用专项负责人。
3. **判断负责端。** 用户未指定端时，结合问题描述、功能职责和开发工作项判断：界面、交互、显示等通常属于客户端；服务端规则、结算、持久化等通常属于服务器。这是待证据支持的归属判断，不能仅凭“在界面上看到问题”就判为客户端。跨端问题按能确定的修复责任指派；无法可靠判断时简短询问缺失信息。
4. **选实际执行角色。** 客户端缺陷取功能工作项的“客户端”成员，服务器缺陷取“服务器”成员；不默认取“客户端Leader”或“服务器Leader”。执行角色与 Leader 为同一人时正常指派该人；仅有 Leader、执行角色为空或有多名成员且无法区分时，继续查相关开发任务，仍不能确定才询问。功能工作项的“当前负责人”可能是美术或 QA，不能替代开发角色。
5. **写入缺陷经办人。** 用 `meta-roles` 核对角色语义，从功能工作项的 `work_item_attribute.role_members` 获取实际成员，再解析／核实该项目的 `user_key`。把此人写入新缺陷自身的“经办人／执行人”角色；不要把功能工作项的“客户端”角色 ID 直接套到缺陷类型。预览和创建后回读均核对最终人员及端分类；交付时简述自动指派依据并附所参考的功能工作项链接。

**DOBE 英雄功能的默认口径：** 用户本次明确确认，普通英雄／英雄养成相关缺陷默认指派 **赵文龙**。依据是“【英雄养成】英雄养成系统开发”的“客户端”角色；王一夫是该工作项的客户端 Leader。另一条“【英雄养成】L3 POLISH”将客户端列为王一夫，不据此改变普通英雄功能的默认指派。此默认不覆盖用户后续明确指定的人员、端或专项范围；明确属于服务器的问题仍按服务器职责查询。建单时实时解析人员身份，不硬编码历史 `user_key`；若发现明确的职责变更，说明冲突并核实，不静默换人。

## 组装与预检

缺陷默认简约：用截图、关键文字和少量上下文把核心问题或改动思路讲清楚，只保留对处理有用的信息。

- 标题点明页面/功能和核心问题；正文直接写现状或期望改动，简单问题用几句话或少量要点即可。
- 用户提供截图时，上传并附到缺陷中，优先让图片与关键文字一起可见；本地路径不能当成协作者可访问的资料链接。
- 不机械套用背景、复现步骤、影响分析、范围、验收条件等完整模板，不重复同一要求，不堆套话。只有问题确实需要时才补充相应信息。
- Unity 页面、Prefab、脚本等相关文件位置仅在能帮助定位且易于核实时补充；不是提单前置，不为简单缺陷强制查代码，也不猜测路径。
- 没有实机复现证据时不要虚构复现率或已确认的错误行为。平台要求的必填字段仍需准确填写。

创建使用 `workitem create`，模板放进 `fields`。**每个 `field_value` 必须是字符串**：

| 内容 | 值的形式 |
| --- | --- |
| 名称、描述、模板 ID、单选 option_id | 字符串；描述可用 Markdown |
| 多选字段 | 先把 `[{"option_id":"…"}]` 序列化为 JSON 字符串 |
| 多关联工作项（如影响版本） | 先把真实 ID 数组 `[1234567890]` 序列化为 JSON 字符串 |
| 创建时的报告人/经办人 | `role_owners` 值为序列化后的 `[{"role":"角色ID","owners":["user_key"]}]` |

创建时设置 `role_owners`；创建后修改角色用 `workitem update` 的 `role_operate`。普通字段更新仍用 `fields`。角色 ID 和 user_key 均取实时查询，不能用普通飞书 `open_id` 替代。

Windows PowerShell 下，较长中文正文、JSON 和 MQL 优先放 UTF-8 文件，由 Python 读取并以参数数组调用 CLI，避免 shell 改写引号、换行、反引号或 `$()`。PowerShell 5 的 `>` 默认编码不适合作为 UTF-8 JSON 写法；不要通过默认 ASCII 管道传递带中文的 Python 源码。下面仅预览，不创建：

```python
import json
import subprocess
from pathlib import Path

# cli 为已定位的官方可执行文件；payload 是包含三个顶层键的 UTF-8 JSON。
# project_key、work_item_type、fields；fields 的每个 field_value 都是字符串。
payload = json.loads(Path(payload_path).read_text(encoding="utf-8"))
result = subprocess.run(
    [str(cli), "workitem", "create", "--params",
     json.dumps(payload, ensure_ascii=True), "--dry-run", "--format", "json"],
    capture_output=True, check=False,
)
preview = json.loads(result.stdout.decode("utf-8"))
assert result.returncode == 0 and preview["dry_run"] is True
assert preview["params"] == payload
```

预览只验证请求组装，不证明服务端业务校验通过。确认目标、字段、版本与人员符合已授权范围后，去掉 `--dry-run` 执行一次，立即保存返回的 `work_item_id`。创建前可按标题查询已有记录以防续接重建；查到同名记录应核对内容与任务证据，不仅凭同名认领。

## 回读、修正和交付

```text
meegle workitem get --project-key SPACE_KEY --work-item-id CREATED_ID --fields _all --format json
```

- 核对空间、类型、标题、完整描述、模板、影响版本、严重程度、平台/端分类和状态。`fields=["_all"]` 要检查分页；如指定 `page_size`，在 `--params` 里传数字。
- 报告人/经办人从 `work_item_attribute.role_members` 核对；另查 `current_status_operator` 确认实际待办人。`work_item_fields` 中同名人员字段可能没有 value，不能只看这一处判定未指派。
- 富文本回读可能调整空行；比较内容、表格与 ID 等语义，不因等价换行重新覆盖全文。
- 自动化可能补充验证人、版本归属等字段。回读发现与本次意图冲突的默认值时，只修正已创建的精确对象。例如出现平台已设全平台，但“Bug端分类”仍默认 Android，应实时查该字段选项，再按本次业务范围修正。更新返回空结果也必须再次回读。
- 创建超时或响应不明时先查是否已产生对象，不盲目重放创建；拿到 ID 后只针对该对象回读或修正，不另建替代缺陷。权限错误按原错误处理。
- 用户要链接时，用已验证 host、空间 `simple_name`、类型 key 和 ID 组成 `https://HOST/SIMPLE_NAME/TYPE_KEY/detail/ID`，再以 `meegle url decode --url URL --format json` 核对 `url_kind=workitem_detail` 和 ID。`simple_name` 与 `project_key` 不可互换；本地 `url decode` 使用显式 `--url`，不依赖业务命令的 `--params`。
- 最终交付链接、标题、经办人、影响版本和状态，说明实际完成的是建单/指派。不要把建单成功说成代码开发或联调完成。

## 官方参考

- [Meegle CLI 官方仓库](https://github.com/larksuite/meegle-cli/blob/main/README.zh-CN.md)
- [创建工作项流程](https://github.com/larksuite/meegle-cli/blob/main/skills/meegle/references/sop-create-workitem.md)
- [认证流程](https://github.com/larksuite/meegle-cli/blob/main/skills/meegle/references/auth-guard.md)
- [MQL 基础](https://github.com/larksuite/meegle-cli/blob/main/skills/meegle/references/mql-basics.md)与[运算符](https://github.com/larksuite/meegle-cli/blob/main/skills/meegle/references/mql-operators.md)：写查询前按需读取。
- [链接规则](https://github.com/larksuite/meegle-cli/blob/main/skills/meegle/references/url-links.md)
