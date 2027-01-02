from pathlib import Path
import re, html
base = Path('dist/index.html')
s=base.read_text()
# Accurate Chinese title and description, matching visible app content.
title='循环系统学习实验室 | 内科学期末复习·心电图与血流动力学'
description='免费中文医学互动学习网页，按人卫版内科学第10版循环系统章节顺序导学，包含3D心脏解剖、肺与体循环、压力容积环、12导联心电图及心肾机制；支持离线学习。仅供教学。'
canonical='https://xiaobai076.github.io/cardio-study-lab/'
s=re.sub(r'<title>.*?</title>',lambda _:f'<title>{title}</title>',s,count=1)
s=re.sub(r'<meta name="description"[^>]*>',lambda _:f'<meta name="description" content="{description}">',s,count=1)
s=re.sub(r'<meta property="og:title"[^>]*>',lambda _:f'<meta property="og:title" content="{title}">',s,count=1)
s=re.sub(r'<meta property="og:description"[^>]*>',lambda _:f'<meta property="og:description" content="{description}">',s,count=1)
s=s.replace('<meta name="apple-mobile-web-app-title" content="CardioMechanics">','<meta name="apple-mobile-web-app-title" content="循环系统实验室">')
s=s.replace('</head>',f'<link rel="canonical" href="{canonical}">\n<meta property="og:url" content="{canonical}">\n<meta property="og:locale" content="zh_CN">\n</head>',1)
intro='<div class="limit-note"><h1 style="font-size:clamp(19px,3vw,25px);line-height:1.3;margin:0 0 6px;color:var(--ink)">内科学循环系统互动学习实验室</h1><p style="margin:0 0 6px">免费中文期末复习：从心脏解剖、肺循环与体循环，到心衰、高血压、瓣膜病、血流动力学、12导联心电图和心肾机制。先理解机制，再做互动自测。网页无需登录或AI额度。</p><p style="margin:0"><a href="https://github.com/xiaobai076/cardio-study-lab" target="_blank" rel="noopener">项目源码、使用指南及版权说明</a> · 简化模型仅供学习，与教材出版社无官方隶属关系。</p></div>'
s=s.replace('<section class="view" id="view-learn">','<section class="view" id="view-learn">'+intro,1)
# Make the module navigation work well on phones with Chinese text instead of unlabeled icons.
labels=[('learn','章节导学'),('anatomy','心脏与循环'),('sim','血流动力学'),('ecg','心电图'),('renal','心肾机制'),('library','病例预设'),('reference','说明与来源')]
nav='<nav class="nav" role="tablist" aria-label="学习模块">'+''.join(f'<button data-view="{k}" role="tab" aria-selected="{"true" if k=="learn" else "false"}"'+(' class="active"' if k=='learn' else '')+f'><span>{v}</span></button>' for k,v in labels)+'</nav>'
s=re.sub(r'<nav class="nav" role="tablist".*?</nav>',lambda _:nav,s,count=1,flags=re.S)
s=s.replace('循环系统学习实验室 <span class="v">1.0</span>','循环系统学习实验室 <span class="v">2.2</span>').replace('左心室压力－容积环</div>\n      </div>\n    </div>','五个互动实验 · 15章导学</div>\n      </div>\n    </div>',1)
# Scope module style and override the upstream mobile rule that hides nav labels.
style="""
<style>
.nav{flex:1 1 auto;gap:4px;display:flex;flex-wrap:wrap;justify-content:flex-end}
.nav button{min-height:42px;white-space:nowrap;font-size:14px;padding:9px 12px}
.nav button span{display:inline!important}
@media(max-width:900px){.topbar-inner{padding:10px 12px;gap:7px}.brand{flex:1}.nav{flex:1 0 100%;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-left:0;gap:3px}.nav button{justify-content:center;white-space:normal;min-height:38px;padding:6px 2px;font-size:13px}.nav button span{display:inline!important}.topbar{position:relative}.wrap{padding:12px}}
#ecg-module{background:#f7fbfa;padding:clamp(12px,2.5vw,24px);border-radius:12px}
.module-jump{display:inline-block;color:var(--accent);background:var(--accent-soft);border:1px solid var(--line);border-radius:8px;padding:12px 16px;font-size:15px;font-weight:650;cursor:pointer;margin:8px 0}
</style>
"""
s=s.replace('</head>',style+'</head>',1)
# Insert the modules in the same HTML document, but app scripts must wait until after core initialization.
# Each fragment contains a JS script; modules create their own interactive UI while hidden. On tab switch dispatch event.
contents=[]
for key in ('anatomy','ecg','renal'):
    frag=Path(f'modules/{key}.html').read_text()
    if key=='ecg':frag=frag.replace('<!-- ECG_COURSE -->',Path('modules/ecg-course.html').read_text())
    # Ensure module body and script are kept together and all source is inline.
    assert f'id="{key}-module"' in frag or f"id='{key}-module'" in frag, key
    contents.append(f'<section class="view" id="view-{key}">{frag}</section>')
s=s.replace('</div><!-- /wrap -->','\n'.join(contents)+'\n</div><!-- /wrap -->',1)
s=s.replace("if(v==='sim')draw();\n  window.scrollTo","if(v==='sim')draw();\n  document.dispatchEvent(new CustomEvent('cardio:view',{detail:v}));\n  window.scrollTo",1)
# Add contextual navigation between relevant chapter and module without forcing external English pages.
s=s.replace("let html=`<div class=\"lesson\"><div class=\"lesson-eyebrow\">${l.eyebrow}</div><h2>${l.title}</h2><div class=\"dek\">${l.dek}</div>`;","""let html=`<div class="lesson"><div class="lesson-eyebrow">${l.eyebrow}</div><h2>${l.title}</h2><div class="dek">${l.dek}</div>`;
  let lab={1:['anatomy','打开中文心脏解剖与循环'],2:['renal','打开中文心肾与体液调节'],3:['ecg','进入中文12导联心电图练习'],4:['anatomy','查看冠脉与心脏解剖'],5:['renal','查看血压、RAAS与药理'],6:['anatomy','回顾解剖'],7:['anatomy','复习左右循环'],8:['anatomy','观察心脏瓣膜'],9:['anatomy','复习心脏结构'],10:['anatomy','复习瓣膜结构'],11:['ecg','观察室速与室颤'],12:['anatomy','观察体循环'],14:['ecg','复习心律'],15:['renal','回顾心肾关系']}[l.n];
  if(lab)html+=`<button class="module-jump" data-lab="${lab[0]}">${lab[1]}</button>`;""",1)
s=s.replace("host.querySelectorAll('[data-gosim]').forEach","host.querySelectorAll('[data-lab]').forEach(b=>b.addEventListener('click',()=>switchView(b.dataset.lab)));\n  host.querySelectorAll('[data-gosim]').forEach",1)
s=s.replace('本页压力容积模型心率固定，不能模拟心律失常。','压力容积模型心率固定；用上方中文心电图模块观察简化的节律波形。')
s=s.replace('左室教学模型 · 心率固定','左室教学模型 · 心率固定')
s=s.replace('<h3>模拟模型的边界</h3>','<h3>模拟模型的边界</h3><p>本站的心脏解剖与血流、心电图、心肾与药理模块均为附加的中文教学模型：结构和波形为简化示意，心肾模块仅做机制方向推演。它们彼此独立，不构成病人数字孪生，不能进行诊断和处方决策。</p>')
# Make the distributed HTML truly self-contained: include upstream license inline for offline use.
license_text=Path('dist/LICENSE-CardioMechanics.txt').read_text()
s=s.replace('<a href="./LICENSE-CardioMechanics.txt">完整许可</a>','<a href="#license-text" onclick="document.getElementById(\'license-text\').open=true">完整许可</a>')
s=s.replace('</footer>','</footer><details id="license-text" style="margin:16px;padding:16px;max-width:100%;overflow-wrap:anywhere"><summary>开源许可及署名</summary><pre style="white-space:pre-wrap;font-size:12px;line-height:1.5">'+html.escape(license_text)+'</pre></details>',1)
assert 'data-lab=' in s and 'cardio:view' in s
base.write_text(s)
print('Integrated all modules:',len(s),'characters')
