"""Render three representative screenshots per theme and test the exported HTML."""
from pathlib import Path
import argparse, json, os
from playwright.sync_api import sync_playwright, expect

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


# Test the same self-contained file published by GitHub Pages.
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_BIN'),args=['--no-sandbox'])
 url=(root/'docs/index.html').as_uri()
 page=browser.new_page(viewport={'width':1440,'height':860},accept_downloads=True)
 errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.route('http**/*',lambda r:r.abort())
 page.goto(url)
 base_names={x['id']:x['name'] for x in json.loads((root/'examples/themes.json').read_text())}
 total=len(base_names)+len(json.loads((root/'skills/work-report-html/references/spacedesign-presets.json').read_text()))
 assert page.locator('a.style').count()==total
 categories=json.loads((root/'examples/categories.json').read_text())
 assert page.locator('details.catalog-group').count()==len(categories)
 assert page.locator('details.catalog-group[open]').count()==1
 font_entry=page.get_by_role('link',name='字体样本馆',exact=False)
 assert font_entry.get_attribute('href').endswith('/typography.html')
 assert page.get_by_role('link',name='布局参考',exact=False).get_attribute('href').endswith('/layouts.html')
 assert page.get_by_role('link',name='配色实验室',exact=False).get_attribute('href').endswith('/colors.html')
 assert page.get_by_role('link',name='图标与组件库',exact=False).get_attribute('href').endswith('/components.html')
 for g in categories:
  box=page.locator('details[data-category="'+g['id']+'"]')
  assert [a.get_attribute('href')[1:] for a in box.locator('a.style').all()]==g['styles']
 q=page.get_by_role('searchbox')
 q.fill(base_names['forest'])
 assert page.locator('a.style:visible').count()==1
 q.press('Enter')
 page.wait_for_url('**/*#forest')
 expect(page.locator('h1')).to_have_text(base_names['forest'])
 report=page.frame_locator('#report')
 report.locator('body.forest h1').wait_for()
 report.get_by_role('link',name='03 执行流程').click()
 report.get_by_role('button',name='放大',exact=True).click()
 assert report.locator('#zoom-value').inner_text()=='125%'
 with page.expect_download() as result:
  page.get_by_role('link',name='下载 HTML').click()
 assert result.value.suggested_filename==(base_names['forest']+'.html')
 assert result.value.path().read_bytes()==(root/'examples/forest/report.html').read_bytes()
 q.fill('零匹配样例')
 assert page.locator('#empty').is_visible()
 page.get_by_role('button',name='清除搜索').click()
 assert page.locator('details.catalog-group:visible').count()==len(categories)
 assert page.locator('a.style').count()==total
 assert page.locator('a.style[aria-current]:visible').count()==1
 q.fill('工程技术')
 assert page.locator('details.catalog-group:visible').count()==1
 assert page.locator('a.style:visible').count()==len(next(g for g in categories if g['id']=='engineering')['styles'])
 page.get_by_role('button',name='清除搜索').click()
 page.reload()
 expect(page.locator('h1')).to_have_text(base_names['forest'])
 assert not errors,errors
 if not args.check_only and os.environ.get('GALLERY_QA_SCREENSHOT'):
  page.screenshot(path=os.environ['GALLERY_QA_SCREENSHOT'])
 page.close()
 page=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 page.goto(url)
 assert not page.locator('#sidebar').is_visible()
 page.get_by_role('button',name='☰ 目录').click()
 assert page.locator('#sidebar').is_visible()
 page.get_by_role('searchbox').fill('经营')
 page.get_by_role('link',name=base_names['cobalt'],exact=False).click()
 assert not page.locator('#sidebar').is_visible()
 expect(page.locator('h1')).to_have_text(base_names['cobalt'])
 assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
 # Each first-level studio is a real same-site page and needs no external assets.
 for slug,title in [('typography','字体样本馆'),('layouts','布局参考'),('colors','配色实验室'),('components','图标与组件库')]:
  studio=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce')
  requests=[]
  studio.on('request',lambda request: requests.append(request.url) if request.url.startswith(('http:','https:')) else None)
  studio.goto((root/'docs'/f'{slug}.html').as_uri())
  assert title in studio.title(), (slug,studio.title())
  assert studio.locator('a[href="./index.html"], a[href="index.html"]').count(), slug
  assert studio.evaluate('document.documentElement.scrollWidth <= innerWidth'), slug
  assert not requests,requests
  studio.close()
 browser.close()
 print('gallery: search, empty state, desktop/mobile navigation, direct links and download passed')
