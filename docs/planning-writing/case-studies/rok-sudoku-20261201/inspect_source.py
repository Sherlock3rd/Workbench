from pathlib import Path
import json, hashlib
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

root = Path(__file__).parent
source = root / 'source'
images = root / 'images'
images.mkdir(exist_ok=True)
wb = load_workbook(source / 'rok-sudoku.xlsx', data_only=False)
manifest, styles = [], {}
lines = []
for si, ws in enumerate(wb):
    lines.append(f'\n# {ws.title} ({ws.max_row} rows x {ws.max_column} cols)\n')
    nonempty=[]
    for row in ws:
        cells=[f'{c.coordinate}: {c.value}' for c in row if c.value is not None]
        if cells:
            lines.append(' | '.join(cells))
            nonempty.append(row[0].row)
    styles[ws.title] = dict(max_row=ws.max_row,max_col=ws.max_column,last_value_row=max(nonempty,default=0),merges=[str(r) for r in ws.merged_cells.ranges],columns={k:dict(width=v.width,hidden=v.hidden) for k,v in ws.column_dimensions.items()},rows={str(k):v.height for k,v in ws.row_dimensions.items() if v.height},cells={c.coordinate:dict(style_id=c.style_id,font=c.font.name,size=c.font.sz,bold=c.font.b,color=str(c.font.color),fill=c.fill.fgColor.rgb,align=c.alignment.horizontal,wrap=c.alignment.wrap_text) for row in ws for c in row if c.value is not None})
    for i,im in enumerate(ws._images,1):
        data=im._data()
        p=images/f'{si+1:02d}-{i:02d}.{im.format}'
        p.write_bytes(data)
        a=im.anchor
        manifest.append(dict(sheet=ws.title,index=i,path=p.relative_to(root).as_posix(),width=im.width,height=im.height,anchor=f'{get_column_letter(a._from.col+1)}{a._from.row+1}',sha256=hashlib.sha256(data).hexdigest()))
(source/'all-cells.txt').write_text('\n'.join(lines),encoding='utf-8')
(source/'layout.json').write_text(json.dumps(styles,ensure_ascii=False,indent=2),encoding='utf-8')
(source/'image-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps([dict(sheet=s,rows=v['max_row'],last_value_row=v['last_value_row'],images=sum(x['sheet']==s for x in manifest)) for s,v in styles.items()],ensure_ascii=False,indent=2))
print('images',len(manifest))
