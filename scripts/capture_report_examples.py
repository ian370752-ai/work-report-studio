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
   assert page.locator('.metric').count()==3 and (page.locator('.bar').count()==6 or page.locator('.deep-values li:visible, .deep-table tbody tr:visible').count()==6)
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
      css.textContent='main section:not([data-shot="'+shot+'"]),footer{display:none!important}.rail{position:static!important;display:flex!important;flex-direction:row!important;align-items:center!important;width:auto!important;padding:14px 5%!important;gap:18px!important}.rail nav{flex-direction:row!important}.rail .fiction{margin-top:0!important}.brand span{width:auto!important;margin-left:0!important}.blue-teal main{margin-left:0!important}section{max-width:none!important;min-height:0!important;padding-block:31px!important}.hero{min-height:655px!important}#workflow .flowview{max-height:343px}#workflow .flowview svg{max-height:330px}';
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
 categories=json.loads((root/'examples/categories.json').read_text())
 assert sum(len(g['styles']) for g in categories)==total
 assert page.locator('#groupNav .primaryLink').count()==len(categories)
 assert page.locator('#toolNav .primaryLink').count()==4
 assert page.locator('aside.primary').is_visible() and page.locator('aside.secondary').is_visible()
 a=page.locator('aside.primary').bounding_box();d=page.locator('aside.secondary').bounding_box()
 assert d['x'] >= a['x']+a['width']
 for g in categories:
  page.locator('[data-primary="'+g['id']+'"]').click()
  expect(page.locator('#detailTitle')).to_have_text(g['name'])
  assert [l.get_attribute('href')[1:] for l in page.locator('#detailNav a').all()]==g['styles']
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
 assert page.locator('a.style[aria-current]:visible').count()==1
 q.fill('工程技术')
 assert page.locator('a.style:visible').count()==len(next(g for g in categories if g['id']=='engineering')['styles'])
 page.get_by_role('button',name='清除搜索').click()
 for id,name,section in [('typography','字体样本馆','en'),('layouts','布局参考','data'),('colors','配色实验室','dark'),('components','图标与组件库','icon')]:
  page.locator('[data-primary="'+id+'"]').click()
  expect(page.locator('#title')).to_have_text(name)
  assert page.locator('aside.primary').is_visible() and page.locator('aside.secondary').is_visible()
  page.locator('[data-section="'+section+'"]').click()
  page.wait_for_url('**/*#'+id+'/'+section)
  assert page.locator('#studio-'+id).is_visible()
  expect(page.locator('[data-section="'+section+'"]')).to_have_attribute('aria-current','page')
  tool=page.frame_locator('#studio-'+id)
  if id=='typography':
   expect(tool.locator('[data-cat="en"]')).to_have_attribute('aria-pressed','true')
  elif id=='layouts':
   expect(tool.get_by_role('button',name='数据分析',exact=True)).to_have_attribute('aria-pressed','true')
  elif id=='colors':
   expect(tool.locator('[data-group="深色"]')).to_have_attribute('aria-pressed','true')
  elif id=='components':
   expect(tool.locator('button[data-filter="icon"]')).to_have_attribute('aria-pressed','true')
 second=page.get_by_role('separator',name='调整二级导航宽度')
 first=page.get_by_role('separator',name='调整一级导航宽度')
 original=page.locator('aside.secondary').bounding_box()['width']
 box=second.bounding_box()
 page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2)
 page.mouse.down();page.mouse.move(box['x']+box['width']/2-54,box['y']+box['height']/2,steps=6);page.mouse.up()
 changed=page.locator('aside.secondary').bounding_box()['width']
 assert changed==original-54,(changed,original)
 original_first=page.locator('aside.primary').bounding_box()['width']
 first.press('ArrowRight')
 assert page.locator('aside.primary').bounding_box()['width']==original_first+10
 page.goto(url+'#forest');expect(page.locator('h1')).to_have_text(base_names['forest'])
 assert page.locator('aside.secondary').bounding_box()['width']==changed
 page.reload()
 expect(page.locator('#title')).to_have_text(base_names['forest'])
 assert page.locator('aside.secondary').bounding_box()['width']==changed
 second.dblclick();assert page.locator('aside.secondary').bounding_box()['width']==original
 first.dblclick();assert page.locator('aside.primary').bounding_box()['width']==original_first
 assert not errors,errors
 if not args.check_only and os.environ.get('GALLERY_QA_SCREENSHOT'):
  page.screenshot(path=os.environ['GALLERY_QA_SCREENSHOT'])
 page.close()
 page=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 page.goto(url)
 assert page.locator('aside.primary').is_visible() and page.locator('aside.secondary').is_visible()
 q=page.get_by_role('searchbox');q.fill('经营')
 page.get_by_role('link',name=base_names['cobalt'],exact=False).click()
 expect(page.locator('#title')).to_have_text(base_names['cobalt'])
 page.locator('[data-primary="typography"]').click()
 expect(page.locator('#title')).to_have_text('字体样本馆')
 assert page.locator('aside.primary').is_visible() and page.locator('aside.secondary').is_visible()
 assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
 # Each first-level studio is a real same-site page and needs no external assets.
 for slug,title in [('typography','字体样本馆'),('layouts','布局参考'),('colors','配色实验室'),('components','图标与组件库')]:
  studio=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce')
  requests=[]
  studio.on('request',lambda request: requests.append(request.url) if request.url.startswith(('http:','https:')) else None)
  studio.goto((root/'docs'/f'{slug}.html').as_uri())
  assert title in studio.title(), (slug,studio.title())
  if slug=='typography':
   samples=json.loads(studio.locator('#fonts').text_content())
   times=[r for r in samples if r['family']=='Times New Roman']
   assert sorted(r['cat'] for r in times)==['en','num']
  assert studio.locator('a[href="./index.html"], a[href="index.html"]').count(), slug
  assert studio.evaluate('document.documentElement.scrollWidth <= innerWidth'), slug
  assert not requests,requests
  studio.close()
 browser.close()
 print('gallery: search, empty state, desktop/mobile navigation, direct links and download passed')
