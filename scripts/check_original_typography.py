"""Count authored typefaces across actual visible text in every original report."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
cfg = json.loads((root / 'examples/original-typography.json').read_text())
url = os.environ.get('REPORT_STUDIO_URL') or (root / 'docs/index.html').as_uri()
last_counts = {}
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'), args=['--no-sandbox'])
    for width in (1440, 390):
        page = browser.new_page(viewport={'width': width, 'height': 900}, reduced_motion='reduce')
        for style, spec in cfg['styles'].items():
            page.goto(url + '#' + style)
            expect(page.locator('#referenceArtBtn')).to_have_text('原创风格')
            preview = page.frame_locator('#report')
            sample = preview.locator('.orig-fonts:visible')
            expect(sample).to_have_count(1)
            roles = {cfg['families'][spec[key]]['stack'].split(',')[0].strip(' "').casefold() for key in ('title', 'body', 'detail', 'accent') if key in spec}
            seen = sample.evaluate(r"""r=>{
                const nodes=[r,...(document.querySelector('#work[data-original-chrome]>.top')?[document.querySelector('#work[data-original-chrome]>.top')]:[])];
                const fonts={};
                for(const start of nodes){
                 const w=document.createTreeWalker(start,NodeFilter.SHOW_TEXT);
                 while(w.nextNode()){
                  const n=w.currentNode,e=n.parentElement;
                  if(!n.textContent.trim().match(/[\p{L}\p{N}]/u)||!e||e.closest('[aria-hidden=true],[hidden],script,style')||!e.getClientRects().length)continue;
                  const font=getComputedStyle(e).fontFamily.split(',')[0].trim().replace(/^["']|["']$/g,'').toLowerCase();
                  fonts[font]=n.textContent.trim().slice(0,30);
                 }
                }
                return fonts;
            }""")
            assert set(seen) <= roles, (style, width, seen, roles)
            assert len(seen) <= 4, (style, width, seen)
            if style == 'maison':
                assert 'didot' in seen, (style, width, seen)
            face=cfg['families'][spec['body']]['stack'].split(',')[0].strip(' "')
            assert sample.locator('.deep-flow-graphic:visible svg text').first.evaluate('(e)=>getComputedStyle(e).fontFamily').find(face) >= 0
            assert sample.evaluate("(e)=>e.ownerDocument.documentElement.scrollWidth <= e.ownerDocument.documentElement.clientWidth+1")
            last_counts[style]=len(seen)
        page.close()
    browser.close()
print("10 original reports at desktop/mobile widths; visible authored font counts:", last_counts)
