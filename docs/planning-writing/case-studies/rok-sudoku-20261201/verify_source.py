from pathlib import Path
import json, subprocess, concurrent.futures, csv, io, re
from openpyxl.utils import get_column_letter
from openpyxl import load_workbook
root=Path(__file__).parent
source=root/'source'
info=json.loads((source/'workbook-info.json').read_text(encoding='utf-8-sig'))['data']
cli=r'C:\Users\liuweichen\AppData\Roaming\npm\lark-cli.cmd'
def read_sheet(s):
    sid=s['sheet_id']; r=f"A1:{get_column_letter(s['column_count'])}{s['row_count']}"
    args=[cli,'sheets','+csv-get','--spreadsheet-token',info['token'],'--sheet-id',sid,'--range',r,'--max-chars','500000','--as','user']
    p=subprocess.run(args,capture_output=True)
    (source/f'{sid}-values.json').write_bytes(p.stdout)
    if p.returncode: return dict(sheet=s['sheet_name'],success=False,error=p.stderr.decode('utf-8',errors='replace'))
    j=json.loads(p.stdout);d=j.get('data',{})
    return dict(sheet=s['sheet_name'],sheet_id=sid,range=r,success=j.get('ok'),has_more=d.get('has_more'),rows=d.get('row_count'),last_index=d.get('row_indices',[])[-1:] )
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    result=list(pool.map(read_sheet,info['sheets']))
(source/'coverage.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
assert all(x['success'] and not x['has_more'] for x in result)
# Keep faulty importer renders separate from real browser screenshots.
diagnostics=source/'render-diagnostics'
diagnostics.mkdir(exist_ok=True)
for p in (root/'screenshots').glob('[0-9][0-9]-*.png'):
    p.rename(diagnostics/p.name)
(diagnostics/'README.md').write_text('# 不合格的导出渲染预览\n\n导出 XLSX 经 artifact-tool 导入渲染后出现黑色背景、合并文字和图文位置失真。它们不是飞书原页面截图，不能作为样式学习或交付验收依据。原文件保留不改；正式证据使用 ../../screenshots/ 中 live-*.png 和 ../../images/ 中原图。\n',encoding='utf-8')
