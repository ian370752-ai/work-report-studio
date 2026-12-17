"""Render three representative screenshots per theme and test the exported HTML."""
from pathlib import Path
import argparse, json, os
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--check-only',action='store_true')
args=parser.parse_args()
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'),args=['--no-sandbox'])
 for theme in json.loads((root/'examples/themes.json').read_text()):
  folder=root/'examples'/theme['id']
  errors=[]
  blocked=[]
  for width,height in [(1440,900),(390,844)]:
   page=browser.new_page(viewport={'width':width,'height':height},reduced_motion='reduce')
   page.on('pageerror', lambda e: errors.append(str(e)))
   def block(route):
    blocked.append(route.request.url)
    route.abort()
   page.route('http**/*',block)
   page.goto((folder/'report.html').as_uri())
   assert page.locator('h1').count()==1
   assert page.locator('.metric').count()==3 and page.locator('.bar').count()==6
   assert page.locator('.node').count()==5 and page.locator('.edge').count()==5
   assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
   page.get_by_role('link',name='02 数据证据').click()
   assert page.evaluate("location.hash")=='#evidence'
   page.get_by_role('button',name='放大',exact=True).click()
   assert page.locator('#zoom-value').inner_text()=='125%'
   if width>800:
    page.locator('.flowview').scroll_into_view_if_needed()
    box=page.locator('.flowview').bounding_box()
    x,y=box['x']+box['width']/2,box['y']+45
    page.mouse.move(x,y)
    page.mouse.down()
    page.mouse.move(x-95,y,steps=5)
    page.mouse.up()
    assert page.locator('.flowview').evaluate('(e)=>e.scrollLeft')>0
   page.get_by_role('button',name='缩小',exact=True).click()
   assert page.locator('#zoom-value').inner_text()=='100%'
   page.get_by_role('button',name='放大',exact=True).click()
   page.get_by_role('button',name='还原',exact=True).click()
   assert page.locator('#zoom-value').inner_text()=='100%'
   assert page.locator('.flowview').evaluate('(e)=>e.scrollLeft')==0
   if width>800 and not args.check_only:
    page.evaluate('document.fonts.ready')
    for shot in ('cover','evidence','workflow'):
     page.evaluate("""shot=>{
      const previous=document.querySelector('#gallery-shot');
      if(previous)previous.remove();
      const css=document.createElement('style');
      css.id='gallery-shot';
      css.textContent='main section:not([data-shot="'+shot+'"]),footer{display:none}.rail{position:static!important;display:flex!important;flex-direction:row!important;align-items:center!important;width:auto!important;padding:14px 5%!important;gap:18px!important}.rail nav{flex-direction:row!important}.rail .fiction{margin-top:0!important}.brand span{width:auto!important;margin-left:0!important}.blue-teal main{margin-left:0!important}section{max-width:none!important;min-height:0!important;padding-block:31px!important}.hero{min-height:655px!important}#workflow .flowview{max-height:343px}#workflow .flowview svg{max-height:330px}';
      document.head.append(css);
      window.scrollTo(0,0);
     }""",shot)
     page.set_viewport_size({'width':1280,'height':760})
     page.screenshot(path=str(folder/f'{shot}.png'),animations='disabled')
   page.close()
  assert not errors,errors
  assert not blocked,blocked
  print(theme['id']+': desktop/mobile, offline, navigation, graph and zoom passed')
 browser.close()

