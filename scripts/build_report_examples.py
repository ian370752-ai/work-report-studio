from pathlib import Path
import json, argparse
from html import escape
ROOT=Path(__file__).resolve().parents[1]
EX=ROOT/'examples'
parser=argparse.ArgumentParser()
parser.add_argument('--check',action='store_true')
args=parser.parse_args()
themes=json.loads((EX/'themes.json').read_text())
polish=json.loads((EX/'report-polish.json').read_text())
polish_css=(EX/'full-report-polish.css').read_text()
orig=json.loads((EX/'original-typography.json').read_text())
orig_styles=orig['styles']
original_css=(EX/'original-refinement.css').read_text()
polish_js=(EX/'full-report-polish.js').read_text()
def polish_script(ids):
 assert polish_js.count('__REPORT_PROFILES__')==1 and polish_js.count('__ORIGINAL_TYPE__')==1
 cfg = {i:{**orig_styles[i], **{r:orig['families'][orig_styles[i][r]]['stack'] for r in ('title','body','detail','accent') if r in orig_styles[i]}} for i in ids if i in orig_styles}
 def encoded(payload):
  return json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('<',chr(92)+'u003c')
 return polish_js.replace('__REPORT_PROFILES__',encoded({i:polish[i] for i in ids})).replace('__ORIGINAL_TYPE__',encoded(cfg))
css=(EX/'report.css').read_text()+'\n'+polish_css+'\n'+original_css
js=(EX/'report.js').read_text()
rows=[('处理时长中位数','48 小时','29 小时','−19 小时'),('24 小时内分派率','82%','94%','+12 个百分点'),('7 天结案率','71%','85%','+14 个百分点')]
metrics=''.join(f'<article class="metric"><span class="idx">0{i+1} / METRIC</span><h3>{a}</h3><strong>{new}</strong><span>基线 {old} <b>{d}</b></span></article>' for i,(a,old,new,d) in enumerate(rows))
chart=''.join(f'<div class="barcol"><b>{n}</b><div class="bar" style="--v:{n/50*100:.0f}%"></div><span>第{i+1}周</span></div>' for i,n in enumerate([48,43,40,36,32,29]))
nodes=[(90,145,'收到异常','自动建单'),(310,145,'信息齐全？','规则校验'),(540,60,'自动分派','24 小时内'),(540,230,'人工补证','回到规则校验'),(790,60,'复核结案','保留证据')]
edges=[('M240 181H310',None),('M460 167H493V96H540',(499,118,'是')),('M460 192H494V266H540',(500,243,'否')),('M615 302V323H385V217',(420,315,'补齐后重验')),('M690 96H790',None)]
flow='<svg id="flow" viewBox="0 0 1030 341" role="img" aria-labelledby="flowTitle flowDesc"><title id="flowTitle">采购异常处理流程</title><desc id="flowDesc">收到异常后检查信息。齐全则自动分派并复核结案。不齐全则人工补证后返回校验。</desc><defs><marker id="arrow" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M1 1l10 5-10 5z" fill="var(--accent)"/></marker></defs>'
for p,l in edges:
 flow+=f'<path class="edge" d="{p}" marker-end="url(#arrow)"/>'
 if l: flow+=f'<text class="edge-label" x="{l[0]}" y="{l[1]}">{l[2]}</text>'
for i,(x,y,title,sub) in enumerate(nodes):
 flow+=f'<g class="node"><rect x="{x}" y="{y}" width="150" height="72" rx="11"/><text x="{x+14}" y="{y+29}">{title}</text><text class="node-sub" x="{x+14}" y="{y+53}">{sub}</text></g>'
flow+='</svg>'
pages={}
for t in themes:
 ident=t['id']
 header=f'<header class="rail"><a class="brand" href="#top"><i></i>工作样本<span>FIELD REPORT / 01</span></a><nav aria-label="报告目录"><a href="#top">01 决策摘要</a><a href="#evidence">02 数据证据</a><a href="#workflow">03 执行流程</a></nav><span class="fiction">虚构样例 · {t["name"]}</span></header>'
 hero=f'''<section class="hero" id="top" data-shot="cover"><div class="hero-copy"><span class="eyebrow">01 / 决策摘要　·　六周试点复盘</span><h1>采购异常处理<br><em>试点复盘</em></h1><p>建议扩大试点，不立即全量。下一轮纳入两个新团队，保留人工复核，并以时效和错派率作为扩围门槛。</p><div class="hero-meta"><span>呈报对象：运营负责人</span><span>示例材料｜非真实经营数据</span></div><a class="cta" href="#evidence">查看试点证据 <span aria-hidden="true">↓</span></a></div><aside class="hero-art"><div class="grid-art" aria-hidden="true"></div><div class="hero-stat"><span>试点末周 · 处理时长中位数</span><strong>29<small> 小时</small></strong><div>基线 48 小时 <b>下降 39.6%</b></div></div><div class="hero-card"><span>本次需要拍板</span><strong>扩大试点，不立即全量</strong><p>两团队 · 两周观察 · 人工兜底</p></div></aside></section>'''
 if ident=='cobalt':
  ticks=''.join(f'<span><b>{n}</b><i style="--h:{n/50:.3f}"></i></span>' for n in [48,43,40,36,32,29])
  hero=hero.replace('<div class="hero-card">',f'<div class="cobalt-ticks" aria-label="六周处理中位数，单位小时：48、43、40、36、32、29" role="img">{ticks}</div><div class="hero-card">')
 if ident=='blue-teal':
  hero=hero.replace('<aside class="hero-art">','<aside class="hero-art"><div class="blue-console-title" aria-hidden="true">协作工作区 <span>六周试点</span></div>')
 if ident=='forest':
  hero=hero.replace('<div class="hero-copy">','<div class="hero-copy"><div class="forest-mast"><span>运营观察</span><span>专题 · 01</span></div>')
 evidence=f'''<section id="evidence" data-shot="evidence"><div class="sectionhead"><span class="eyebrow">02 / 数据证据</span><h2>时效改善，效果仍需验证</h2><p>基线为第 1 周，试点末期为第 6 周；这是前后对比，不是因果估计。</p></div><div class="metrics">{metrics}</div><div class="evidence-grid"><figure class="chart"><figcaption>每周处理时长中位数 <small>小时</small></figcaption><div class="bars" role="img" aria-label="六周依次为48、43、40、36、32、29小时">{chart}</div></figure><div class="reading"><span class="eyebrow">阅读提示</span><h3>先看改善，再看边界</h3><p>以异常单为单位统计。24 小时内分派率用当周新建单作分母；7 天结案率仅在观察满 7 天的异常单上计算。</p><p>第 1 周 120 单，第 6 周 126 单。尚未设立同期对照，不能排除团队熟练度、工单结构变化等解释。</p></div></div></section>'''
 workflow=f'''<section id="workflow" data-shot="workflow"><div class="sectionhead"><span class="eyebrow">03 / 执行流程</span><h2>规则分流，人工兜底</h2><p>只有材料齐全才进入自动分派；补证后必须回到校验，不允许直接结案。</p></div><div class="board"><div class="boardtop"><strong>异常处理流程</strong><div class="controls" aria-label="流程图缩放"><button type="button" data-zoom="out" aria-label="缩小">−</button><output id="zoom-value" aria-live="polite">100%</output><button type="button" data-zoom="in" aria-label="放大">＋</button><button type="button" data-zoom="reset">还原</button></div></div><div class="flowview" tabindex="0" aria-label="流程图画布，可滚动，桌面可拖拽">{flow}</div></div><div class="decision"><div><span class="eyebrow">建议通过的门槛</span><h3>分派率 ≥ 90%；错派率 ≤ 3%</h3><p>新增两个团队，连续观察两周；错派率以抽检的已分派工单为分母，越线则暂停扩围，保留人工分派。</p></div><ol><li>试点第 1 周：运营对齐例外规则</li><li>试点第 2 周：质量同学抽查错派</li><li>试点结束：负责人决定是否扩围</li></ol></div></section>'''
 pages[EX/ident/'report.html']=f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['name']}｜采购异常处理试点复盘</title><style>{css}</style></head><body class="{ident}">{header}<main>{hero}{evidence}{workflow}<footer>工作样本 / 01 <span>全篇数据与流程均为虚构示例，不用于业务判断。</span></footer></main><script>{js}\n{polish_script([ident])}</script></body></html>
'''
gallery=['# 职场汇报 HTML 样例', '', '样例使用同一份虚构材料，方便比较视觉。也可打开[在线样例目录](https://ian370752-ai.github.io/work-report-studio/)搜索和切换。', '']
for t in themes:
 i=t['id']
 gallery += [f'### {t["name"]}', '', t['description'], '', '| 封面与决策 | 数据与正文 | 执行流程 |', '|:--:|:--:|:--:|', '| '+' | '.join(f'[![{label}]({i}/{file}.png)]({i}/{file}.png)' for label,file in [('封面','cover'),('数据','evidence'),('流程','workflow')])+' |','',f'[查看 HTML 源文件]({i}/report.html) · [下载 HTML（保存后用浏览器打开）](https://raw.githubusercontent.com/ian370752-ai/work-report-studio/main/examples/{i}/report.html)','']
# Serve previews over normal URLs; keep the standalone export payload in the catalog.
import re
entries=[]
for theme in themes:
 ident=theme['id']
 if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',ident):
  raise SystemExit(f'Invalid sample ID: {ident}')
 html=pages[EX/ident/'report.html']
 preview_path=f'previews/{ident}.html'
 ready=f'\nif(parent!==window)parent.postMessage({{type:"studio:preview-ready",id:{json.dumps(ident)}}},"*");'
 pages[ROOT/'docs'/preview_path]=html.replace('</script>',ready+'</script>')
 entries.append({**theme,'html':html,'previewPath':preview_path})
if not entries or len({row['id'] for row in entries}) != len(entries):
 raise SystemExit('Sample catalog must be nonempty with distinct IDs')
presets=json.loads((ROOT/'skills/work-report-html/references/spacedesign-presets.json').read_text())
source=(EX/'spacedesign.template.html').read_text()
source=source.replace('</style>', (EX/'preset-identity.css').read_text()+'\n'+polish_css+'\n'+original_css+'\n</style>',1)
assert source.count('<body data-fixed="">')==1
assert source.count('</script>')==1
source=source.replace('</script>','\n'+polish_script([x['id'] for x in presets])+'\n</script>')
preset_keys=[x['id'] for x in presets]
launch="<script>(function(){var allowed=__PRESETS__,value=new URLSearchParams(location.search).get('style');document.body.setAttribute('data-fixed',allowed.indexOf(value)!==-1?value:'flint');})();</script>".replace('__PRESETS__',json.dumps(preset_keys,separators=(',',':')))
ready='\nconst readyId=document.body.dataset.fixed;if(readyId){document.title=names[readyId]+"｜职场汇报";if(parent!==window)parent.postMessage({type:"studio:preview-ready",id:readyId},"*");}\n'
browser_preview=source.replace('</script>',ready+'</script>',1).replace('<body data-fixed="">','<body data-fixed="">'+launch,1)
pages[ROOT/'docs'/'previews'/'styles.html']=browser_preview
for p in presets:
 ident=p['id']
 assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', ident)
 assert f'id="{ident}"' in source
 entries.append({**p, 'mood':[p['palette']], 'keywords':p.get('keywords',[]),'previewPath':'previews/styles.html?style='+ident})
assert len({row['id'] for row in entries}) == len(entries), 'Duplicate styles'
refs=json.loads((EX/'style-references.json').read_text())
assert set(polish)==set(refs) and all(len(p)==12 for p in polish.values())
assert set(orig_styles)=={i for i,ref in refs.items() if not ref.get('url')}
assert all(1<=len({x[r] for r in ('title','body','detail','accent') if r in x})<=4 for x in orig_styles.values())
notes=json.loads((EX/'reference-notes.json').read_text())
assert set(notes)==set(refs) and all(len(n)==4 and all(n) for n in notes.values())
assert set(refs)=={e['id'] for e in entries},'Each preset needs exactly one reference entry'
assert len({r['mark'] for r in refs.values()})==len(refs),'Each preset needs a distinct design marker'
for e in entries:
 ref=refs[e['id']]
 assert bool(ref.get('url')) != bool(ref.get('diagram'))
 assert not ref.get('url') or ref['url'].startswith('https://')
 e['reference']=dict(ref,notes=notes[e['id']],sections=polish[e['id']][9:11])
 if e['id'] in orig_styles:
  selected=orig_styles[e['id']]
  e['reference']['originalType']=[orig['families'][selected[r]]['name'] for r in ('title','body','detail','accent') if r in selected]
  e['reference']['originalTuning']=selected['tuning']
 if 'prompt' not in e:
  e['prompt']=f"制作离线中文版职场汇报，采用{e['name']}。{e['description']}先确认听众、内容改写权限和数据口径，提供代表性预览，确认后导出并验收。"
 e['prompt']+=' 辨识点：'+ref['mark']
# Group IDs are navigation-only; existing style anchors remain stable.
groups=json.loads((EX/'categories.json').read_text())
entries_by_id={e['id']:e for e in entries}
group_ids=[g['id'] for g in groups]
assert len(group_ids)==len(set(group_ids)) and all(re.fullmatch(r'[a-z0-9-]+',g) for g in group_ids)
styled=[(g,t) for g in groups for t in g['styles']]
assert len(styled)==len(entries) and sorted(t for g,t in styled)==sorted(entries_by_id), 'Every style must be in exactly one category'
entries=[dict(entries_by_id[t],category=g['id'],categoryName=g['name'],categoryFit=g['fit']) for g,t in styled]
template_payload=json.dumps(source,ensure_ascii=False).replace('<','\\u003c')
catalog=json.dumps(entries,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
template=(EX/'gallery.template.html').read_text()
assert template.count('__CATALOG__')==1
assert template.count('__DESIGN_TEMPLATE__')==1
pages[ROOT/'docs'/'index.html']=template.replace('__CATALOG__',catalog).replace('__DESIGN_TEMPLATE__',template_payload)

# Build both README indexes from the exact entries shipped to the gallery.
gallery_url = 'https://ian370752-ai.github.io/work-report-studio/'
def cell(value):
 return str(value).replace('\\','\\\\').replace('|','\\|').replace('\n',' ').strip()

index = [
 f'**{len(groups)} 大类、{len(entries)} 套风格。** 在线预览可跨类搜索、修改风格提示词并下载当前 HTML。若内置浏览器没显示正文，可点「直接打开样例」。每套样例的证据展示、流程图与中文/数字排版均按该风格处理。工具栏首位的「参考网站」可打开参考页；没有明确公开链接的样例，按钮显示「原创风格」，可查看版式示意图；这些样例默认按标题、正文和数字或标注收敛字体，必要时用第四类作少量强调；同一字体的字重与颜色变化、图标不计。每套的风格提示词旁列出布局、排版、标志元素和交互四项参考。',
 f'[字体样本馆]({gallery_url}#typography/zh)：中文标题和正文独立选字，支持按简称、字名和场景搜索；搭配英文和数字后可复制 CSS。',
 f'[布局参考]({gallery_url}#layouts/all)：查看不同页面结构、适用场景和不建议使用的情况。',
 f'[配色实验室]({gallery_url}#colors/all)：试配、自定义颜色并检查文字对比度。',
 f'[图标与组件库]({gallery_url}#components/all)：浏览、预览并复制常用汇报图标、组件和图表。',
 '',
 '| 一级分类 | 样例 | 适用场景 | 辨识点 |',
 '|:--|:--|:--|:--|',
]
for row in entries:
 index.append(f'| {cell(row["categoryName"])} | [{cell(row["name"])}]({gallery_url}#{row["id"]}) | {cell(row["fit"])} | {cell(row["reference"]["mark"])} |')
index += ['', '<details>', '<summary>展开基础样例的预览截图和源码</summary>', '']
suffix = ['</details>', '']
pages[EX/'README.md']='\n'.join(gallery[:4] + index + gallery[4:] + suffix)

readme=ROOT/'README.md'
start='<!-- report-gallery:start -->'
end='<!-- report-gallery:end -->'
original=readme.read_text()
base_previews = '\n'.join(gallery[4:]).replace('](','](examples/').replace('(examples/https://','(https://')
block = (start + f'\n## 样例画廊\n\n[在线查看全部样例：左侧搜索与切换]({gallery_url})\n\n'
         + '\n'.join(index) + '\n' + base_previews + '\n' + '\n'.join(suffix) + end)
if start in original:
 left,tail=original.split(start,1)
 right=tail.split(end,1)[1]
 updated=left+block+right
else:
 marker='## 三种内容处理方式'
 assert marker in original
 updated=original.replace(marker,block+'\n\n'+marker,1)
pages[readme]=updated
for file,data in pages.items():
 if args.check:
  if not file.exists() or file.read_text()!=data: raise SystemExit(f'需要重新生成：{file.relative_to(ROOT)}')
 else:
  file.parent.mkdir(parents=True,exist_ok=True)
  file.write_text(data,encoding='utf-8')
print(f'{len(pages)} 个样例与画廊目标已'+('核对' if args.check else '生成'))

