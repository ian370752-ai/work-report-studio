import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
root=Path.cwd()
styles=json.loads((root/'examples/style-references.json').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'),args=['--no-sandbox'])
 for width in (1440,390):
  page=b.new_page(viewport={'width':width,'height':890},reduced_motion='reduce')
  for id in styles:
   page.goto((root/'docs/index.html').as_uri()+'#'+id)
   f=page.frame_locator('#report')
   marker=f.locator('.deep-evidence-panel:visible')
   expect(marker).to_have_count(1)
   if id=='ribbon':expect(f.locator('#ribbon .metricStack')).to_have_css('transform','none')
   found=f.locator('body').evaluate("""root=>{
    const out=[];
    for(const e of root.querySelectorAll('*')){
      if(!e.getClientRects().length||e.closest('[hidden]'))continue;
      const cs=getComputedStyle(e);
      if(cs.transform==='none'&&cs.rotate==='none')continue;
      const m=new DOMMatrix(cs.transform==='none'?undefined:cs.transform);
      const angled=(cs.rotate!=='none'&&!/^(0|0deg)$/.test(cs.rotate))||[m.m12,m.m21,m.m13,m.m23,m.m31,m.m32].some(x=>Math.abs(x)>.014);
      if(!angled)continue;
      const intentional=e.matches('.brand i,.tabcard,.src-mark i,.proofFrame');
      out.push({scope: e.tagName+'#'+(e.id||'')+'.'+(typeof e.className==='string'?e.className:''),intentional});
    }
    return out;
   }""")
   if found and not all(x['intentional'] for x in found): print(width,id,found,flush=True)
   assert all(x['intentional'] for x in found),(width,id,found)
  page.close()
 b.close()
print('29 styles × 2 widths: no unintentional panel rotation.')
