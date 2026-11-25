# 分享版的运行依赖与操作入口

本 Skill 提供流程、规范和证据判断，不自带飞书账号、游戏工程、Unity、电脑控制插件或业务代码访问权。使用接收者自己的已授权工具。已有团队 Lark/REA Skill 时优先按其当前指南操作，不重复安装同一能力。

## 飞书

优先使用可用的飞书连接器或 `lark-cli`。先检查 `lark-cli --version`、对应命令 `--help` 和当前登录身份；复杂参数用命令的 `--print-schema`。下面是本次验证过的命令入口，具体参数以接收者实际版本为准。

| 目标 | 入口 |
| --- | --- |
| 验证登录身份与权限 | `lark-cli auth status --json --verify` |
| 读取文档/提取 Wiki 实际对象 | `lark-cli doc +fetch`；必要时 `lark-cli wiki --help` 查节点读取 |
| 读取正文图片 | `lark-cli doc +media-download` / `+media-preview` |
| 工作簿与页签清单 | `lark-cli sheets +workbook-info` |
| 完整读取表格值与样式 | `+csv-get` / `+cells-get` |
| 合并、行高列宽 | `+sheet-info` |
| 新建表格或向已有表新增页签 | `+workbook-create --sheets` / `+table-put --sheets`，预演确认实际新建范围 |
| 更新指定单元格 | `+cells-set` |
| 内嵌功能配图 | `+cells-set-image` |
| 批量合并/尺寸设置 | `+batch-update`，具体 operation 由当前 schema 确认 |
| 导出验收 | `+workbook-export` |
| 原文尾部追加表格链接 | `lark-cli doc +update`，先读取当前末尾块并核对插入方式 |

### 调用约定

- 操作用户文档时显式确认用户身份；本流程通常使用 `--as user`，不把 bot 资源当作用户资源。
- 已有当前任务授权直接沿用。缺少权限时只处理当前所需范围；不要复制发送者的登录态或申请无关权限。
- 文件参数和 `@file` 使用工作目录下的相对路径；大段 JSON/XML 写文件，不在 shell 字符串中拼接。
- 写前 `--dry-run` 核对 token、sheet ID、单元格、内容和图片路径。预演不证明真实写入成功。
- 真实写入看退出码及 `ok == true`，不能按旧 OpenAPI 的顶层 `code == 0` 判断。错误后先回读实际状态，防止重复建表或重复插图。

图片插入示例（尖括号参数均须替换为实际值）：

```text
lark-cli sheets +cells-set-image --spreadsheet-token <实际表格token> --sheet-id <实际页签ID> --range A24 --image images/game-only.png --as user --dry-run
```

确认目标后按同一请求执行，再查 `+cells-get`/`+sheet-info` 并打开实际页签。图片对象或 richData 单元格可能不出现在普通 CSV/绘图对象列表；验收以真实图片映射和实际显示为准。

如果没有飞书写入能力，继续完成本地需求稿和配图映射，说明尚未写回；不能把本地文件冒充飞书交付。

## 代码与 DOBE 包分析

有源码时直接用搜索和代码阅读工具；有 CodeAsk 等连接器时使用接收者自己的连接。游戏截图仍需相应游戏、Unity 工程或已有可信截图。

分享包可选附带 `scripts/dobe_lua.py`，来自同一仓库的 `rea-assist`，SHA-256 记在包清单。Python 3 标准库即可列目录与执行专用解码，但还需接收者自己的匹配 `ls.dat` 和 `luac_v2.exe`；可选 LuaDec 用于反编译及反汇编。本包不包含这些二进制。

```text
python scripts/dobe_lua.py --help
python scripts/dobe_lua.py list --package <实际ls.dat路径> --match "*目标页面*"
python scripts/dobe_lua.py decode --package <实际ls.dat路径> --member <已确认成员.ls> --compiler <实际luac_v2.exe路径> --out-root <工程外证据目录> --dry-run
```

只选择目标模块；有 LuaDec 时再添加当前帮助支持的 `--luadec` 参数。脚本只支持已验证的编译器指纹：`925745f19f208a09b8f08c3bb590a262a79b32a5fcb498255a36182c49137edb`。未知版本应改用匹配的分析工具或补充验证，不绕过指纹检查。脚本不运行 Lua 或游戏；重建代码和实际运行分别表述。

## 可迁移的执行记录

在 work 仓库中，继续按已有 Registry/Run Manifest 管理父 Lark 和专项运行。独立分享环境若没有这些工具，在任务目录保存等价的 JSON/Markdown 记录即可，不要求复制发送者整套仓库：

- 用户授权、源文档、目标 token/sheet ID/单元格与写入范围；
- 预演文件、图片映射、已有内容快照及成功响应；
- 内容/元数据/每幅图片/实际显示/原文链接的独立回读结果；
- 已完成位置与剩余缺口；失败时先回读，仅恢复本次更改的图片/单元格，保留原内容。

工具缺失只阻塞依赖它的步骤。包中方法不会赋予账号权限，也不表示所有页面已实现。
