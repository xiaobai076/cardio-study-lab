from pathlib import Path
import json,re
orig=Path('upstream/index.html').read_text()
head,rest=orig.split('<script>',1)
core,ui=rest.split('/* ══════════════════════════════════════════════════════════════════\n   PART B.',1)
# Original numerical engine is preserved; only the display layer and teaching content change.
names={
'normal':('正常心脏','正常的压力容积环：充盈、等容收缩、射血、等容舒张。先播放心动周期，注意瓣膜何时开闭。'),
'exercise':('运动状态','收缩力和回心血量增加，观察每搏量如何变化。本模型心率固定，不能演示真实运动时的心率代偿。'),
'hypovol':('低血容量','回心血量减少，心室舒张末期容积下降，观察环宽与每搏量的变化。'),
'dobut':('收缩力增强','收缩力增强时心室排空能力提高，观察收缩末期容积及射血分数。'),
'vasocon':('后负荷增加','动脉压力上升，射血阻力增加；比较正常环，观察剩余容积和每搏量。'),
'vasodil':('后负荷降低','降低动脉负荷后，心室可更容易排空。观察压力与容积如何同时改变。'),
'hf':('射血分数降低型心衰（HFrEF）','收缩能力下降，收缩末期残血增多，射血分数降低；慢性心衰常有扩张及充盈压升高。'),
'hfpef':('射血分数保留型心衰（HFpEF）','心室僵硬、舒张充盈压升高。射血分数不低并不等于充盈正常或没有心衰。'),
'shock':('心源性休克示意','严重泵功能障碍使灌注不足，模型展示低压低输出，不用于判断真实患者是否休克。'),
'rcm':('限制型心肌病','舒张受限使充盈压升高；观察舒张末期压力容积曲线。'),
'hcm':('肥厚型心肌病示意','心室腔偏小、壁僵硬，舒张功能异常。此模型不能模拟动态流出道梗阻。'),
'htnheart':('高血压性心脏病','长期压力负荷可致心室肥厚和舒张障碍。观察高后负荷及僵硬心室。'),
'as':('主动脉瓣狭窄','射血出口狭窄，左室与主动脉之间出现压力差。打开峰值左室压力观察。'),
'ai':('慢性主动脉瓣反流','舒张期血液反流回左室，容量负荷增大；环宽并不等于有效前向每搏量。'),
'acuteai':('急性主动脉瓣反流','未适应的心室突然承受反流，充盈压可明显升高。与慢性反流对比。'),
'ms':('二尖瓣狭窄','舒张期从左房进入左室受阻；左房压力可升高。本模型不包含显式左房与肺循环。'),
'amr':('慢性二尖瓣反流','收缩期部分血液回流左房，等容阶段可消失；射血分数可能高估有效前向泵血。'),
'acutemr':('急性二尖瓣反流','突然反流可使左房压力骤升；对比慢性代偿后扩张的左室。'),
'pre_tavr':('主动脉瓣置换前','严重主动脉瓣狭窄示意，注意左室与主动脉的峰值压力差。'),
'post_tavr':('主动脉瓣置换后','比较术前与术后模拟压力梯度；仅供机制理解。'),
'pre_mvr':('二尖瓣手术前','严重二尖瓣反流时总射血与有效前向射血不同。'),
'post_mvr':('二尖瓣手术后','比较反流减少后等容阶段及射血指标；不能预测患者疗效。'),
'pre_crtp':('心脏再同步治疗前','失同步收缩的示意性泵功能障碍；不直接模拟传导或起搏。'),
'post_crtp':('心脏再同步治疗后','通过预设的功能参数展示恢复协调收缩的示意效果，不用于治疗决策。')}
meta={k:{'name':n,'short':n,'sig':'观察压力、容积与射血的改变','desc':d,'teach':'<p>'+d+'</p><p class="pearl">先预测变化，再调整一个参数，最后解释机制。数值仅为教学示意。</p>','chips':[],'evidence':'原始 CardioMechanics 模型，非患者数据'} for k,(n,d) in names.items()}
stages={'phys':'正常生理与负荷','hf':'心衰与心肌病','valve':'瓣膜病','intervention':'干预前后对比'}
append='\nconst ZH='+json.dumps(meta,ensure_ascii=False)+';\nconst ZHG='+json.dumps(stages,ensure_ascii=False)+';\nfor(const g of GROUPS){g.label=ZHG[g.id];for(const k of g.keys)Object.assign(CONDITIONS[k],ZH[k],{stage:g.label});}\n'
core+=append
# Chapter titles are concise paraphrased labels following published chapter order.
chapters=[
('总论','先把血液怎么走、心脏怎么泵和压力怎么产生连起来。',[
('血液循环路线','<div class="flow"><b>全身组织</b> → 上下腔静脉 → 右心房 → 三尖瓣 → 右心室 → 肺动脉瓣 → 肺动脉 → <b>肺毛细血管</b> → 肺静脉 → 左心房 → 二尖瓣 → 左心室 → 主动脉瓣 → 主动脉 → 全身组织</div><p>肺循环负责气体交换，体循环负责组织供血。动静脉按血流方向命名，不按含氧量。</p>',None),
('心动周期','心房血液流入心室；心室收缩时房室瓣先闭合（第一心音），射血；动脉瓣闭合（第二心音），等容舒张。打开压力容积环，沿逆时针观察四期。','normal'),
('决定心输出量的因素','心输出量＝心率×每搏量；每搏量＝舒张末期容积−收缩末期容积；射血分数＝每搏量÷舒张末期容积。前负荷是充盈程度，后负荷是射血时承受的负荷，收缩力是肌肉主动收缩能力。先固定正常环，分别调一个滑块。','normal')], '主动脉瓣打开时是哪一期？','射血期；左室压力超过主动脉压力后打开。'),
('心力衰竭','从泵衰竭到淤血，理解症状为什么出现。',[('收缩性心衰','心肌收缩力减弱→每搏量下降→灌注不足，剩余血量增加；用正常虚线比较收缩末期容积和EF。','hf'),('舒张性心衰','心肌僵硬→相同容积需要更高充盈压。EF可以保留，但肺静脉压升高可致气促。','hfpef'),('左衰与右衰','左心充盈压高可导致肺淤血；右心衰可致体静脉淤血、水肿。交感和RAAS激活短期维持灌注、长期可增加心脏负荷。本左室模型不能真实模拟右衰和肺水肿。',None)],'EF正常能否排除心衰？','不能；需结合症状、体征及客观充盈压/结构功能等证据。'),
('心律失常','电活动异常会影响机械收缩。',[('传导路线','窦房结→心房→房室结→希氏束→左右束支→浦肯野纤维。P波代表心房除极，QRS代表心室除极，T波主要是心室复极。',None),('从心电图理解节律','房颤：心房无有效规律收缩且心室反应常绝对不规则；室早：起源于心室的提前搏动，常见宽大畸形QRS；房室传导阻滞是传导延迟或中断。<p><a href="https://lubdubappguide.com/" target="_blank" rel="noopener">打开外部3D心电图与传导演示（英文）</a>。本页压力容积模型心率固定，不能模拟心律失常。</p>',None)],'P波与QRS波分别代表什么？','心房除极和心室除极。'),
('动脉粥样硬化与冠心病','从供需失衡理解缺血，再理解梗死。',[('缺血与坏死','斑块使冠状动脉管腔变窄；斑块不稳定及血栓可出现急性冠脉综合征。缺血不一定坏死，心梗涉及心肌损伤伴缺血证据。',None),('对泵血的影响','心肌缺血或梗死造成收缩功能下降时，可用低收缩力场景理解后果；这不是冠脉阻塞模拟。','hf')],'心绞痛与心梗能否仅凭疼痛程度区分？','不能；需结合病史、心电图、肌钙蛋白等判断。'),
('高血压','理解血管阻力与心脏负荷。',[('压力与血流','在简化的稳态关系中，平均动脉压约由心输出量与外周阻力决定；动脉压力升高使左室射血负荷增加。','vasocon'),('长期变化','长期压力负荷可能造成左室肥厚、顺应性下降。切换高血压性心脏病，比较舒张曲线。','htnheart')],'后负荷增加时，为何射血可能减少？','左室需克服更大的射血负荷；在其他条件相同的简化情景下，排空受限。'),
('心肌疾病','关注心室大小、壁厚、舒张和收缩。',[('扩张型心肌病','心室扩张及收缩能力下降是典型特征；用HFrEF场景理解泵衰竭。','hf'),('肥厚与限制型','肥厚型常有舒张异常，有些存在流出道梗阻；限制型以充盈受限为特征。模型只展示僵硬与小腔的简化变化。','hcm'),('心肌炎','炎症可导致心肌损伤、心律失常及心功能不全。依据临床与检查综合判断。',None)],'心室壁变厚一定代表收缩功能更好吗？','不一定；舒张顺应性可下降，某些还存在流出道梗阻。'),
('先天性心血管病','用两条循环及左右压力差理解分流。',[('分流方向','房缺、室缺和动脉导管未闭可产生左向右分流并使肺血流增多；实际方向取决于两侧压力阻力。严重肺血管病变可使方向逆转。',None),('模型边界','单左室模型没有双心室及肺循环，不能直接模拟分流。先回看总论血流路线。',None)],'为何左向右分流可增加肺血流？','体循环侧血液进入肺循环侧并增加肺循环流量。'),
('心脏瓣膜病','瓣膜开闭决定哪一期受阻或漏血。',[('主动脉瓣狭窄与反流','狭窄影响收缩射血，反流影响舒张。比较左室与主动脉压力差。','as'),('主动脉瓣反流','舒张期主动脉血逆流进左室，容量负荷增加；试比较急慢性场景。','ai'),('二尖瓣狭窄','舒张期左房到左室受阻，肺淤血风险增加。','ms'),('二尖瓣反流','收缩期回流左房，等容收缩阶段可不明显。返流时环宽反映总容积变化，原模型CO不等于真实前向心输出量。','amr')],'主动脉瓣反流和二尖瓣反流分别发生在何时？','主动脉瓣反流主要在舒张期，二尖瓣反流主要在收缩期。'),
('心包疾病','心包约束与心腔充盈。',[('积液与压塞','当心包内压力升高并妨碍心脏充盈时可发生压塞，静脉回流与输出受影响；缩窄性心包炎会限制舒张。此模型不能模拟心包内压。',None)],'心脏压塞为什么导致心输出量下降？','外部压力妨碍舒张充盈，每搏量可能下降。'),
('感染性心内膜炎','感染、瓣膜损伤和栓塞形成联系。',[('机制','病原体侵及心内膜，常在瓣膜形成赘生物，可导致瓣膜反流、栓塞及持续感染。血培养和超声心动图等是评估的重要组成。',None)],'瓣膜受损后为什么可出现新的杂音？','结构损害改变血流，反流或异常湍流可能产生杂音。'),
('心脏骤停与心脏性猝死','认识电紊乱和机械泵衰竭的区别。',[('关键区别','骤停为有效循环突然丧失；室颤时电活动紊乱而无有效机械射血。无脉电活动可有电活动但无有效循环。教学模型不能代替实际复苏训练。',None)],'存在心电活动能否证明有效循环？','不能；电与机械功能是两个不同层面。'),
('主动脉和周围血管病','理解血管壁、灌注和回流。',[('不同机制','夹层是血液进入主动脉壁并形成假腔；动脉闭塞使远端组织缺血；静脉血栓主要妨碍回流，并可能发生肺栓塞。此模型不模拟这些局部血管事件。',None)],'动脉闭塞与静脉血栓主要影响什么？','前者主要影响供血，后者主要影响回流。'),
('心血管神经症','学习鉴别，而不是将症状简单归因于心理。',[('临床思维','心悸、胸闷、胸痛等有多种病因；不能仅凭症状认定存在器质性病变，亦不能贸然排除。需结合病史、体征及相应检查。',None)],'单凭紧张时心悸可诊断心血管神经症吗？','不能，需要评估其他可能病因。'),
('肿瘤心脏病学','建立肿瘤治疗与心血管不良反应的联系。',[('机制导学','部分抗肿瘤治疗可能影响心肌、血管或电活动。需了解基线风险，并区分心功能下降、缺血、血压变化和心律问题。',None)],'为什么治疗前后需要比较心脏功能？','帮助识别可能的新发功能变化，具体评估依据临床方案。'),
('其他心血管疾病','从代谢疾病回到心血管风险。',[('糖尿病与循环系统','糖尿病与动脉粥样硬化、高血压及心衰风险相关；代谢、血管内皮及心肌改变相互影响。复习冠病、高血压和心衰机制。',None)],'为什么糖尿病不仅是血糖问题？','长期代谢异常可影响血管及心肌，并增加心血管疾病风险。')
]
lessons=[]
for i,(title,dek,steps,q,a) in enumerate(chapters,1):
    ss=[]
    for title2,desc,preset in steps:
        h=desc if desc.startswith('<') else '<p>'+desc+'</p>'
        row={'t':title2,'h':h}
        if preset: row['action']={'label':'进入中文模拟器：'+names[preset][0],'preset':preset}
        ss.append(row)
    ss.append({'t':'闭卷回忆（先想再展开）','h':'<p><strong>'+q+'</strong></p><details><summary>查看参考答案</summary><p>'+a+'</p></details>'})
    lessons.append({'n':i,'eyebrow':'人卫第10版 · 循环系统 · 第'+str(i)+'章导学','title':title,'dek':dek,'steps':ss,'check':['能不用提示解释本章核心机制','隔一段时间换问法后仍能答对']})
ui=re.sub(r'const LESSONS=\[.*?\n\];','const LESSONS='+json.dumps(lessons,ensure_ascii=False)+';',ui,flags=re.S)
# Replace only visible text within HTML/JS UI; avoid replacing code identifiers.
mapping={'Pressure–Volume Loop Simulator':'左心室压力－容积环','CardioMechanics <span class="v">2.0</span>':'循环系统学习实验室 <span class="v">1.0</span>','Simulator':'模拟实验','Learn':'章节导学','Library':'病例预设','Reference':'说明与来源','Condition':'选择状态','Physiology / pathology':'生理／病理状态','Mechanical support (layer on top)':'机械循环支持（进阶选项）','No support':'无辅助','IABP · balloon pump':'IABP · 主动脉内球囊反搏','Impella · trans-valvular pump':'Impella · 跨瓣辅助泵','Reference loop (dotted)':'虚线参考环','Automatic':'自动对照','None':'无','Normal heart':'正常心脏','Same heart, no support':'同一心脏，无辅助','Before treatment':'干预前','Pinned loop':'固定参考环','Pin this loop':'固定当前环','Clear':'清除','Automatic picks the most useful comparison.':'自动选择对照。','Determinants':'影响泵血的因素','Contractility':'收缩力','Preload':'前负荷','Afterload':'后负荷','Unstressed volume':'无应力容积','Diastolic stiffness (EDPVR)':'舒张期僵硬度 (EDPVR)','Stiffness':'僵硬度','amplitude':'幅度','Curvature':'曲率','Support settings':'辅助支持设置','Continuous LV drain':'持续左室引流','Retrograde flow ':'逆向流量 ','Left Ventricular Pressure–Volume Loop':'左心室压力－容积环','Normal physiology · resting':'正常静息','Normal':'正常','PV loop':'压力容积环','ESPVR · contractility':'ESPVR · 收缩力','EDPVR · compliance':'EDPVR · 舒张顺应性','Ea · arterial load':'Ea · 动脉负荷','Hover the loop to trace pressure, volume and valve events through the cardiac cycle.':'观察环上的点，或点击播放，理解压力、容积和瓣膜事件。','Pressure – time':'压力－时间','Volume – time':'容积－时间','LV volume':'左室容积','Stroke volume':'每搏量（总）','Ejection fraction':'射血分数','Cardiac output':'估算心输出量*','Aortic BP':'主动脉血压','VA coupling':'心室－动脉耦联','Stroke work':'每搏功','Efficiency':'机械效率','Filling':'充盈','diastole':'舒张期','Iso. contraction':'等容收缩','all valves shut':'瓣膜均关闭','Ejection':'射血','AV open':'主动脉瓣开启','Iso. relaxation':'等容舒张','Animate the cycle':'播放心动周期','Teaching':'慢速学习','Real-time':'实时','Fast':'快速','Overlays':'图层设置','What to draw on the loop':'选择显示的曲线','ESPVR (contractility)':'ESPVR（收缩力）','EDPVR (compliance)':'EDPVR（顺应性）','Arterial elastance Ea':'动脉弹性 Ea','PVA energy shading':'PVA 能量','Stroke-work fill':'每搏功区域','Aortic pressure lines':'主动脉压力线','Peak LV pressure':'左室峰值压力','Valve-event labels':'瓣膜事件','What you\'re seeing':'正在观察的机制','Stage 1 · Physiology':'正常生理','Handbook':'15章学习地图','Progress':'自评进度','Conditions library':'病例预设库','Every condition is a live, calibrated simulation, not a static picture. Open any card to load it into the simulator, then move the sliders to see how it responds. Signatures describe the loop\'s shape; the evidence line points to the trials and physiology behind it.':'点击预设打开模拟器，先预测，再改变参数。仅用于机制学习。','CardioMechanics 2.0 · Educational use only. Not for clinical decisions':'CardioMechanics 中文学习改编 · 仅供教学，不用于临床决策','Model: time-varying elastance + Windkessel · Physics after Nick Mark MD · Sagawa · Suga · Sunagawa · Kelly':'原模型：时变弹性 + Windkessel；Nick Mark 等 · MIT'}
# Translate literal text nodes (including leading/trailing whitespace) without touching markup.
for en,zh in sorted(mapping.items(),key=lambda x:-len(x[0])):
    head=head.replace('>'+en+'<','>'+zh+'<')
head=head.replace('lang="en"','lang="zh-CN"').replace('data-theme="champagne"','data-theme="monitor"',1)
head=re.sub(r'<title>.*?</title>','<title>循环系统学习实验室</title>',head)
head=re.sub(r'<link rel="(?:manifest|preconnect)"[^>]*>','',head)
head=re.sub(r'<link href="https://fonts.googleapis.com[^>]*>','',head)
head=re.sub(r'<link rel="apple-touch-icon" sizes[^>]*>','',head)
head=head.replace('<section class="view active" id="view-sim">','<section class="view active" id="view-sim"><div class="limit-note">左室教学模型 · 心率固定（输出按75次/分估算），瓣膜反流时每搏总容积变化及估算心输出量不能代表有效前向流量。非诊疗工具。</div>')
head=head.replace('<span id="progress-txt">','<span id="progress-txt">').replace('<div class="learn-layout">','<div class="limit-note">人卫《内科学》第10版 · 第三篇（2024年，ISBN 9787117365710）15章顺序导学。原创学习解释，并非教材全文。核心章节可交互模拟，其他章节以概念导学为主。自评进度不代表考试成绩。</div><div class="learn-layout">')
head=head.replace('</style>','\n.limit-note{margin:12px 0;padding:12px 16px;border:1px solid var(--line);border-radius:10px;color:var(--ink2);font-size:14px;line-height:1.65}.flow{line-height:2.1;padding:16px;border-radius:10px;background:var(--panel2);font-weight:600;color:var(--ink)}.lesson p{font-size:16px;line-height:1.8}.lesson details{padding:12px;border:1px solid var(--line);border-radius:8px}.lesson summary{cursor:pointer}.lesson .try-btn{white-space:normal;text-align:left}.toc-item{min-height:42px}.foot{line-height:1.8}.axis-txt{font-size:15px}.axis-title{font-size:16px} @media(max-width:700px){.learn-layout{display:block}.learn-toc{position:static;max-height:260px;overflow:auto;margin-bottom:12px}.lesson-nav button{max-width:50%;white-space:normal}.plot-title{font-size:18px}.phases{grid-template-columns:repeat(2,1fr)}}\n</style>')
# Replace exact JS strings with translated UI.
pairs={'Pin a loop first':'先固定一个参考环','Normal heart':'正常心脏','Without ':'无辅助：','Before treatment':'干预前','Pinned: ':'已固定：','Dotted loop: ':'虚线参考：','No reference loop shown.':'无参考环。','LV volume (mL)':'左室容积 (mL)','LV pressure (mmHg)':'左室压力 (mmHg)','Hover the loop to trace pressure, volume and valve events through the cardiac cycle.':'观察压力与容积在心动周期中的变化。','Filling':'充盈','Isovolumetric contraction':'等容收缩','Ejection':'射血','Isovolumetric relaxation':'等容舒张','Pause':'暂停','Animate the cycle':'播放心动周期','Think it through':'想一想','Check your understanding':'自评（延迟复测后再勾选）','Previous':'上一章','Next: ':'下一章：','Open the simulator':'打开模拟器','Open in simulator':'进入模拟器','Evidence &middot; ':'来源 · ','custom':'自定义'}
for en,zh in pairs.items():
    ui=ui.replace("'"+en+"'","'"+zh+"'").replace('>'+en+'<','>'+zh+'<').replace('>'+en+'${','>'+zh+'${')
ui=ui.replace('${order[p.label]} ${p.label}',"${order[p.label]} ${({'MV closes':'二尖瓣闭','AV opens':'主动脉瓣开','AV closes':'主动脉瓣闭','MV opens':'二尖瓣开'})[p.label]}")
ui=ui.replace('LV pressure ${','左室压力 ${').replace('volume ${','容积 ${').replace('aortic ${','主动脉压 ${')
# Replace reference text with accurate, concise source notes; keep simulation math intact.
replacement="""function renderReference(){
$('ref-host').innerHTML=`<h2>说明与来源</h2><div class="ref-section"><h3>学习路径与范围</h3><p>以人民卫生出版社《内科学》第10版，ISBN 9787117365710（2024）第三篇章节顺序为索引。每章为原创机制导学，不是教材全文、考试预测或完整诊疗指南。</p><p><a href="https://medu.pmph.com/readdetail/todetail.action?id=32493" target="_blank" rel="noopener">人卫教材信息</a> · <a href="https://www.yuntaigo.com/book.action?recordid=bm5vbWFvbmM5Nzg3MTE3MzY1NzEw" target="_blank" rel="noopener">目录核对（ISBN）</a> · <a href="https://book.kongfz.com/690242/7819676854/" target="_blank" rel="noopener">完整章节目录核对</a></p></div><div class="ref-section"><h3>模拟模型的边界</h3><p>基于原 CardioMechanics 2.0 的时变弹性及 Windkessel 左室模型；本次只改展示与导学，未改变求解器。单左室、无显式左右心房和肺、无压力感受器反馈、心率固定。不能用于模拟右心衰、肺高压、心脏压塞、心律失常、真实动态流出道梗阻或药物剂量。反流场景的总每搏量和估算心输出量不能代表有效前向流量。所有数字仅作学习示意。</p><p>原模型作者：CardioMechanics Contributors；基于 Nick Mark MD 的 pressure-volume-loops，MIT 许可。<a href="https://github.com/torsades-de-pointes/cardiomechanics" target="_blank" rel="noopener">原项目</a> · <a href="https://github.com/nickmmark/pressure-volume-loops" target="_blank" rel="noopener">上游项目</a> · <a href="./LICENSE-CardioMechanics.txt">完整许可</a>。</p><p>严禁用于患者诊断、治疗或生命支持参数决策。</p></div>`;
}"""
ui=re.sub(r'function renderReference\(\)\{.*?\n\}\n\n/\* ══════════ INIT',lambda m:replacement+'\n\n/* ══════════ INIT',ui,flags=re.S)
ui=ui.replace("loadCondition('normal');\n})();","loadCondition('normal');switchView('learn');\n})();")
ui=re.sub(r'<script>if\(\'serviceWorker\'.*?</script>','',ui)
result=head+'<script>'+core+'/* ══════════════════════════════════════════════════════════════════\n   PART B.'+ui
Path('dist/index.html').write_text(result)
assert len(lessons)==15 and 'const LESSONS=' in result
print('Generated',len(result),'characters, 15 chapters,',len(names),'presets')
