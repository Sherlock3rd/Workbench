from pathlib import Path
import json, html, hashlib, re
root=Path(__file__).parent
source=root/'source'
esc=html.escape
live=[
('live-01-meta.png','局外活动','s4CRxv','第 1–16 行附近','业务流程压缩与本页职责'),
('live-02-overview.png','总览','0eCcBO','第 1–15 行','目标问答与章节层级'),
('live-03-overview-scope.png','总览','0eCcBO','第 12–26 行附近','玩法解释接体验预期'),
('live-04-rule-hierarchy.png','局外活动','s4CRxv','第 16–29 行附近','章节—摘要—主规则—细则'),
('live-05-ui-backfill.png','局外活动','s4CRxv','第 29–38 行附近','假图下方的显示、来源和跳转说明'),
('live-06-art-priority.png','美术需求','oUP7FT','第 17–28 行','左图、中优先级、右新增调整'),
('live-07-tracking-purpose.png','数据打点需求','rXSHcR','第 1–15 行','先目标与承接目录'),
('live-08-tracking-grain.png','数据打点需求','rXSHcR','第 14–28 行','先记录生命周期，再字段'),
('live-09-tracking-fields.png','数据打点需求','rXSHcR','第 29–38 行附近','枚举、计时、提示与异步结果'),
('live-10-tracking-joins.png','数据打点需求','rXSHcR','第 40–55 行附近','跨表关联与统计口径'),
('live-11-level-matrix.png','关卡设计','TdhQ1I','第 38–54 行附近','逐关比较内容目标；右侧有视窗外列'),
('live-12-config.png','配置说明','q7oIH6','第 11–20 行附近','归属与载体的跨行合并；右侧字段需横向阅读'),
('live-13-changelog.png','变更记录','KhG1jK','第 1–4 行','日期、内容、原因、出处')]
manifest=[]
for filename,sheet,sid,region,lesson in live:
    p=root/'screenshots'/filename
    assert p.is_file()
    manifest.append(dict(path='screenshots/'+filename,sheet=sheet,sheet_id=sid,region=region,lesson=lesson,kind='browser_screenshot',revision=328,date='2026-12-01',sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
(source/'screenshot-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
images=json.loads((source/'image-manifest.json').read_text(encoding='utf-8'))
info=json.loads((source/'workbook-info.json').read_text(encoding='utf-8-sig'))['data']
sids={s['sheet_name']:s['sheet_id'] for s in info['sheets']}
def link(sid):return 'https://t6bdpf8yjg.feishu.cn/sheets/Edm5sJKF9hKmvkt1Umbc4YspnEc?sheet='+sid
def figure(p,title,desc,url):
    return f'<figure><a href="{esc(p)}" target="_blank"><img loading="lazy" src="{esc(p)}" alt="{esc(title)}"></a><figcaption><b>{esc(title)}</b><p>{esc(desc)}</p><a href="{esc(url)}">查看源页签</a> · <a href="{esc(p)}" target="_blank">查看全尺寸</a></figcaption></figure>'
parts=['<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ROK 数独策划案 · 本地证据图册</title><style>body{font-family:"Microsoft YaHei",sans-serif;margin:0;background:#f3f5f8;color:#25334b;line-height:1.7}header,main{max-width:1280px;margin:auto;padding:28px}header{padding-bottom:0}a{color:#2463a5}nav{display:flex;gap:22px;flex-wrap:wrap}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(460px,1fr));gap:22px}figure{margin:0;background:white;border:1px solid #d5dce7;border-radius:10px;overflow:hidden}img{width:100%;height:auto;display:block}figcaption{padding:18px}p{margin:8px 0}h2{margin-top:40px}.note{background:#e5edf6;padding:18px;border-radius:8px}@media(max-width:600px){.grid{grid-template-columns:1fr}}</style><header><h1>ROK 数独策划案 · 本地证据图册</h1><p>2026-12-01 · 源 revision 328 · 9 页签 · 13 张实际页面截图 · 31 个原图对象 / 19 张不重复图</p><nav><a href="README.md">案例研究与结论</a><a href="#live">原页面布局</a><a href="#original">全部内嵌原图</a><a href="source/rok-sudoku.xlsx">原始导出工作簿</a></nav><p class="note">图片保留源文档内容与水印。页面截图为可见范围抽样，点击查看全尺寸；超宽表未显示部分不代表内容缺失。下面不包含失真的本地渲染预览。代码、日志实际实现及评审状态未由本图册证明。</p></header><main><h2 id="live">原页面布局 · 看写法如何排成文档</h2><div class="grid">']
for x in manifest:parts.append(figure(x['path'],x['sheet']+' · '+x['lesson'],x['region']+'；真实浏览器截图。',link(x['sheet_id'])))
parts.append('</div><h2 id="original">全部内嵌原图 · 按源页签保留复用关系</h2>')
seen={}
for sheet in dict.fromkeys(x['sheet'] for x in images):
    parts.append('<h3>'+esc(sheet)+'</h3><div class="grid">')
    for x in images:
        if x['sheet']!=sheet:continue
        same=seen.get(x['sha256']);seen.setdefault(x['sha256'],sheet+' '+x['anchor'])
        desc=f"源锚点 {x['anchor']} · {x['width']}×{x['height']} · "+(f'与 {same} 为相同图片字节' if same else '已读取原图')
        parts.append(figure(x['path'],f"{sheet} · 图片 {x['index']:02d}",desc,link(sids[sheet])))
    parts.append('</div>')
parts.append('</main></html>')
(root/'gallery.html').write_text(''.join(parts),encoding='utf-8')
assert len(manifest)==13 and len(images)==31 and len(seen)==19
for x in images:assert hashlib.sha256((root/x['path']).read_bytes()).hexdigest()==x['sha256']
print('gallery: 44 figures, 13 live screenshots, 31 source image objects, 19 unique originals; hashes verified')
