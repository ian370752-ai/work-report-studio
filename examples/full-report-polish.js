(function(){
"use strict";
const spec=__REPORT_PROFILES__;
const originalType=__ORIGINAL_TYPE__;
const weeks=[48,43,40,36,32,29];
const phases=[
 ["收件","收到异常后自动建单，进入资料校验。"],
 ["校验","信息齐全后自动分派；缺少材料时转人工补证。"],
 ["补证","人工补齐材料，返回资料校验，不直接结案。"],
 ["复核","已自动分派的事项经人工复核后结案。"]
];
const fonts={
 ui:'"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",system-ui,sans-serif',
 ping:'"PingFang SC",-apple-system,BlinkMacSystemFont,"Segoe UI","Microsoft YaHei",Roboto,"Helvetica Neue","Noto Sans CJK SC",sans-serif',
 sans:'"Inter","Segoe UI","Microsoft YaHei",Arial,"Noto Sans CJK SC",sans-serif',
 display:'"Manrope","PingFang SC","Microsoft YaHei","Noto Sans CJK SC",system-ui,sans-serif',
 serif:'"Songti SC","Noto Serif CJK SC",SimSun,Georgia,serif',
 classic:'"Times New Roman",Georgia,"Noto Serif CJK SC",serif',
 mono:'"JetBrains Mono","Cascadia Mono","SFMono-Regular",Consolas,"Microsoft YaHei","Noto Sans CJK SC",monospace'
};
const el=(tag,cls,txt)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(txt)n.textContent=txt;return n;};
const set=(n,k,v)=>n.style.setProperty('--deep-'+k,v);
const nav=(id,label)=>{const a=el('a','deep-link',label);a.href='#'+id;return a;};
function accessibleTable(){
 const table=el('table','deep-table');table.append(el('caption',null,'周度处理中位数（小时）'));
 const head=el('thead'),h=el('tr');for(const v of ['周期','处理中位数（小时）']){const th=el('th',null,v);th.scope='col';h.append(th)}head.append(h);table.append(head);
 const body=el('tbody');
 weeks.forEach((v,i)=>{const tr=el('tr'),th=el('th',null,'第 '+(i+1)+' 周');th.scope='row';tr.append(th,el('td',null,String(v)));body.append(tr)});
 table.append(body);return table;
}
function trend(type){
 if(type==='ledger'||type==='telemetry')return accessibleTable();
 const viz=el('div','deep-viz');viz.dataset.viz=type;
 if(['trend','paper','inbox','route'].includes(type)){
  const ns='http://www.w3.org/2000/svg', svg=document.createElementNS(ns,'svg'), p=document.createElementNS(ns,'polyline');
  svg.setAttribute('viewBox','0 0 480 140');svg.setAttribute('aria-hidden','true');
  const pts=weeks.map((v,i)=>[25+i*86,114-(v-24)*3.7]);p.setAttribute('points',pts.map(point=>point.join(',')).join(' '));svg.append(p);
  pts.forEach(([x,y])=>{const c=document.createElementNS(ns,'circle');c.setAttribute('cx',x);c.setAttribute('cy',y);c.setAttribute('r',4);svg.append(c)});viz.append(svg);
 }
 const list=el('ol','deep-values');
 weeks.forEach((v,i)=>{const li=el('li'), label=el('span',null,'第 '+(i+1)+' 周'), val=el('strong',null,String(v)), bar=el('i');bar.setAttribute('aria-hidden','true');bar.style.setProperty('--height',(v/50*100)+'%');li.append(label,val,bar);list.append(li)});viz.append(list);
 if(type==='spread'||type==='hero'){
  const lead=el('div','deep-number-spread');
  for(const [name,value] of [['第 1 周｜基线','48 小时'],['第 6 周｜试点末期','29 小时']]){const d=el('div');d.append(el('span',null,name),el('strong',null,value));lead.append(d)}
  viz.prepend(lead);
 }
 return viz;
}
function boardTools(container){
 const graph=container.querySelector('svg');if(!graph)return;
 const slot=el('div','deep-board-view');slot.tabIndex=0;slot.role='region';slot.setAttribute('aria-label','执行流程图，可以缩放并滚动');
 const bar=el('div','deep-board-tools'), message=el('output','deep-board-output','适应宽度');message.setAttribute('aria-live','polite');
 const inner=el('div','deep-board-scale');
 let scale=100;
 for(const [label,delta] of [['缩小',-25],['放大',25],['适应宽度',0]]){
  const b=el('button','deep-button',label);b.type='button';
  b.onclick=()=>{scale=delta?Math.min(200,Math.max(75,scale+delta)):100;inner.style.width=scale+'%';inner.style.minWidth=scale===100?'0':Math.round(scale*3.4)+'px';message.textContent=scale===100?'适应宽度':scale+'%';if(!delta)slot.scrollTo(0,0)};
  bar.append(b);
 }
 bar.append(message);container.prepend(bar);
 graph.before(slot);slot.append(inner);inner.append(graph);
}
function ruleList(type){
 const list=el('div','deep-phases');list.dataset.flow=type;
 const basic=['docs','register','axis','topology','lanes'].includes(type);
 const defs=basic?[[phases[0],phases[1]], [phases[2],phases[3]]].flat():phases;
 defs.forEach(([label,txt],i)=>{
  let box;
  if(['faq','thread','checklist'].includes(type)){
   box=el('details','deep-phase');box.open=i===0;box.append(el('summary',null,label),el('p',null,txt));
  }else{
   box=el('article','deep-phase');
   box.append(el('span','deep-phase-num',type==='diff'?(i===2?'+':'='):String(i+1).padStart(2,'0')),el('h3',null,label),el('p',null,txt));
  }
  list.append(box);
 });
 return list;
}
function evidence(data,chartStyle,dataTitle,id){
 if(!data)return;
 data.classList.add('deep-evidence');data.dataset.evidence=chartStyle;
 const bars=data.querySelector('[data-block="bars"]');
 if(!bars)return;
 const nested=!!bars.closest('figure'),region=el(nested?'div':'figure','deep-evidence-panel');
 const cap=el(nested?'div':'figcaption','deep-panel-title');cap.append(el('strong',null,dataTitle),el('span',null,'第 1–6 周 · 小时'));
 region.append(cap);
 const isTable=chartStyle==='ledger'||chartStyle==='telemetry';
 const first=trend(chartStyle);region.append(first);
 // All precise observations stay readable. Alternative view is only offered where it adds information.
 if(!isTable){
  const btn=el('button','deep-button deep-data-toggle','查看逐周表格');btn.type='button';btn.setAttribute('aria-expanded','false');
  const table=accessibleTable();table.id='deep-table-'+id;table.hidden=true;btn.setAttribute('aria-controls',table.id);
  cap.append(btn);region.append(table);
  btn.onclick=()=>{table.hidden=!table.hidden;btn.setAttribute('aria-expanded',String(!table.hidden));btn.textContent=table.hidden?'查看逐周表格':'收起逐周表格'};
 }
 bars.replaceWith(region);
 const stats=data.querySelector('[data-block="stats"]');
 // Preserve bespoke regions (the WorkBuddy evidence band and three static editorial covers).
 if(stats&&id!=='workbuddy'&&stats.parentElement===data&&region.parentElement===data){
  const layout=el('div','deep-data-layout');layout.dataset.dataLayout=chartStyle;
  stats.before(layout);
  if(['spread','frames','hero'].includes(chartStyle))layout.append(region,stats);
  else layout.append(stats,region);
 }
}
function process(flow,flowStyle,flowTitle){
 if(!flow)return;
 flow.classList.add('deep-process');flow.dataset.process=flowStyle;
 const graphic=flow.querySelector('[data-block="flow"]');
 if(!graphic)return;
 const wrap=el('div','deep-process-layout'), rules=ruleList(flowStyle), graphicWrap=el('div','deep-flow-graphic');
 graphicWrap.append(el('p','deep-panel-title',flowTitle));
 graphic.before(wrap);
 if(['axis','film','slate','diff','register','tickets'].includes(flowStyle)){wrap.append(rules,graphicWrap)}else{wrap.append(graphicWrap,rules)}
 graphicWrap.append(graphic);
 // WorkBuddy already has a composed board; add controls within its existing frame.
 if(!graphic.classList.contains('board'))boardTools(graphic);
}
for(const [id,[chartStyle,flowStyle,head,body,num,weight,titleSize,sectionSize,bodySize,dataTitle,flowTitle,motion]] of Object.entries(spec)){
 const base=document.body.classList.contains(id)&&document.querySelector('[data-shot="evidence"]');
 const root=base?document.body:document.getElementById(id);if(!root)continue;
 root.classList.add('full-refined');root.dataset.deepMotion=motion;
 const profile=originalType[id];
 if(profile){
  root.classList.add('orig-fonts');
  const tokens={ot:profile.title,ob:profile.body,od:profile.detail,oa:profile.accent||profile.title,ow:profile.heading,oh1:profile.h1+'px',oh2:profile.h2+'px',op:profile.bodyPx+'px',ol:profile.leading};
  for(const [key,value] of Object.entries(tokens))root.style.setProperty('--'+key,value);
 }
 set(root,'title-font',fonts[head]);set(root,'text-font',fonts[body]);set(root,'num-font',fonts[num]);set(root,'weight',weight);
 for(const [key,v] of [['title-size',titleSize],['section-size',sectionSize],['body-size',bodySize]])set(root,key,v+'px');
 let data,flow;
 if(base){
  root.classList.add('deep-refined-base');data=root.querySelector('#evidence');flow=root.querySelector('#workflow');
  const old=data?.querySelector('.bars');if(old)old.dataset.block='bars';
  const baseBoard=flow?.querySelector('.board');if(baseBoard)baseBoard.dataset.block='flow';
 }else if(id==='flint'){data=root.querySelector('section:has([data-block="bars"])');flow=root.querySelector('section:has([data-block="flow"])');}else if(id==='catalog'){data=document.getElementById('card-metrics');flow=document.getElementById('card-flow');}else{data=document.getElementById(id+'-data');flow=document.getElementById(id+'-flow');}
 const parent=data?.parentElement;if(parent&&flow?.parentElement===parent&&parent.matches('.dash,.paperGrid,.sky-evidence'))parent.classList.add('deep-content');
 evidence(data,chartStyle,dataTitle,id);process(flow,flowStyle,flowTitle);
}
const chrome=document.getElementById('work');
if(chrome){
 const syncChrome=()=>{
  const orig=Object.keys(originalType).find(id=>chrome.classList.contains(id));
  chrome.toggleAttribute('data-original-chrome',Boolean(orig));
  if(orig)chrome.style.setProperty('--oc',originalType[orig].body);else chrome.style.removeProperty('--oc');
 };
 syncChrome();
 new MutationObserver(syncChrome).observe(chrome,{attributes:true,attributeFilter:['class']});
}
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){
 const observer=new IntersectionObserver(entries=>{for(const e of entries){if(e.isIntersecting){e.target.classList.add('deep-enter');observer.unobserve(e.target)}}},{threshold:.12});
 document.querySelectorAll('.full-refined:not(#workbuddy)[data-deep-motion="reveal"] :is(.deep-evidence-panel,.deep-flow-graphic)').forEach(n=>observer.observe(n));
}
})();
