// Diagnostic render only. Visually verify before treating output as evidence.
import fs from 'node:fs/promises';
import path from 'node:path';
import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';
const root=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(root,'source/rok-sudoku.xlsx')));
const views=[
['01-overview-goals','总览','A1:T20'],['02-overview-scope','总览','B22:T50'],
['03-meta-rules','局外活动','B14:T27'],['04-meta-ui','局外活动','B28:T45'],
['05-meta-states','局外活动','B74:T111'],['06-meta-settlement','局外活动','B113:T165'],
['07-core-input','局内玩法','B49:T80'],['08-core-hint','局内玩法','B82:T113'],
['09-core-result','局内玩法','B137:T188'],['10-level-matrix','关卡设计','C34:T61'],
['11-level-acceptance','关卡设计','C64:T104'],['12-config-map','配置说明','C5:Z29'],
['13-art-handoff','美术需求','B13:T39'],['14-art-states','美术需求','B84:T113'],
['15-tracking-purpose','数据打点需求','B1:T25'],['16-tracking-fields','数据打点需求','B27:T38'],
['17-tracking-join','数据打点需求','B40:T51'],['18-changelog','变更记录','B1:T4']];
await fs.mkdir(path.join(root,'source/render-diagnostics'),{recursive:true});
const manifest=[];
for(const [id,sheetName,range] of views){
  try {const blob=await wb.render({sheetName,range,scale:1.5,format:'png'});
    await fs.writeFile(path.join(root,'source/render-diagnostics',id+'.png'),new Uint8Array(await blob.arrayBuffer()));
    manifest.push({id,sheetName,range,kind:'xlsx_export_render_unverified',path:'source/render-diagnostics/'+id+'.png'});
    console.log(id+' OK');
  }catch(e){manifest.push({id,sheetName,range,error:String(e)}); console.log(id+' ERROR '+e.message);}
}
await fs.writeFile(path.join(root,'source/render-manifest.json'),JSON.stringify(manifest,null,2));
