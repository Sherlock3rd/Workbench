from pathlib import Path
from html import escape
import base64, json, re

ROOT = Path(__file__).parent
SOURCES = json.loads((ROOT/'sources.json').read_text(encoding='utf-8'))
SOURCE = {s['id']: s for s in SOURCES}

def refs(*ids):
    return '<span class="refs">'+''.join(f'<a href="#src-{i}" title="{escape(SOURCE[i]["title"])}">[{i}]</a>' for i in ids)+'</span>'
def image(name, caption):
    mime = 'image/webp' if name.endswith('.webp') else 'image/png'
    data = base64.b64encode((ROOT/'assets'/name).read_bytes()).decode()
    return f'<figure class="official"><img src="data:{mime};base64,{data}" alt="{escape(re.sub('<[^>]+>', '', caption))}" loading="lazy"><figcaption>{caption}</figcaption></figure>'
def table(head, rows):
    return '<div class="table-wrap"><table><thead><tr>'+''.join('<th>'+v+'</th>' for v in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+v+'</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def note(title, text, kind='analysis'):
    return f'<aside class="note {kind}"><b>{title}</b><p>{text}</p></aside>'
def icon(kind):
    return f'<svg class="icon" viewBox="0 0 64 64" aria-hidden="true"><use href="#i-{kind}"/></svg>'
def steps(title, items, caption, cls=''):
    return '<figure class="diagram '+cls+'"><h4>'+title+'</h4><div class="steps">'+''.join(f'<div class="step"><span class="step-no">{n+1:02d}</span>{icon(i)}<b>{h}</b><p>{t}</p></div>' for n,(i,h,t) in enumerate(items))+'</div><figcaption>原创机制示意图 · '+caption+'</figcaption></figure>'
def section(sid, number, title, lead, body, core=False):
    return f'<section id="{sid}"'+(' data-core="true"' if core else '')+f'><div class="section-label">{number}</div><h2>{title}</h2><p class="lead">{lead}</p>{body}</section>'

SYMBOLS='''<svg width="0" height="0" class="symbol-bank" aria-hidden="true"><defs>
<symbol id="i-city" viewBox="0 0 64 64"><path d="M9 55V25l12-10 12 10v30M33 55V13h21v42M39 13V6h9v7M4 55h56M17 55V40h8v15M40 23h7M40 32h7M40 41h7"/></symbol>
<symbol id="i-coin" viewBox="0 0 64 64"><ellipse cx="32" cy="15" rx="22" ry="9"/><path d="M10 15v12c0 12 44 12 44 0V15M10 28v12c0 12 44 12 44 0V28M10 40v10c0 12 44 12 44 0V40"/></symbol>
<symbol id="i-people" viewBox="0 0 64 64"><circle cx="32" cy="16" r="9"/><circle cx="12" cy="26" r="6"/><circle cx="52" cy="26" r="6"/><path d="M18 57V42c0-18 28-18 28 0v15M3 54V43c0-10 12-13 17-6M61 54V43c0-10-12-13-17-6"/></symbol>
<symbol id="i-shield" viewBox="0 0 64 64"><path d="M32 5l24 10v16c0 13-12 23-24 29C20 54 8 44 8 31V15zM20 32l9 9 17-20"/></symbol>
<symbol id="i-clock" viewBox="0 0 64 64"><circle cx="32" cy="33" r="25"/><path d="M32 16v18l14 8M24 3h16"/></symbol>
<symbol id="i-flag" viewBox="0 0 64 64"><path d="M13 59V6M14 9c12-12 24 12 40 0v26c-16 12-28-12-40 0M6 59h22"/></symbol>
<symbol id="i-gift" viewBox="0 0 64 64"><path d="M8 29h48v29H8zM4 19h56v12H4zM32 19v39M32 18C7 22 10 0 21 5c7 3 11 13 11 13zm0 0C57 22 54 0 43 5c-7 3-11 13-11 13z"/></symbol>
<symbol id="i-war" viewBox="0 0 64 64"><path d="M8 6l14 4 33 38-8 8L10 22zM52 5l5 15-36 36-10-9zM5 49l11 11M46 48l13 13"/></symbol>
</defs></svg>'''

overview = '''<p class="opening">WOS 的经营、联盟和战争，并不是三套互不相干的内容。玩家先积累一座城和一支队伍；联盟让这些积累更容易变成奖励；战争让“谁来带队、谁来补兵、谁能守住目标”变得重要；付费则加快或加深其中一部分成长。<strong>真正要拆的是：这四件事怎样互相支持，又会在哪里互相破坏。</strong></p>
<div class="axes">
<a href="#economy"><span>01 / 经济</span><h3>大家有没有东西可赚，赚到后还能不能变强？</h3><p>资源产出与消耗、普通玩家收入、联盟收益差、战后恢复。</p></a>
<a href="#social"><span>02 / 社交</span><h3>不同玩家为什么需要彼此，又为什么成为对手？</h3><p>社交需求、联盟互助、玩家分工、地图与对外争夺。</p></a>
<a href="#progression"><span>03 / 渐进</span><h3>怎样从简单经营，一步步接受长期合作与战争？</h3><p>买量承诺、前期节奏、副玩法承接、服龄与赛事周期。</p></a>
<a href="#monetization"><span>04 / 商业化</span><h3>钱解决了什么问题，买来的成长在哪里发挥作用？</h3><p>不同付费阶段、活动促付费、大超 R 的作用与生态代价。</p></a>
</div>'''+note('全文的观察对象','以国际版 Whiteout Survival 的公开资料为主，查阅日期为 2026-10-15。以下把官方规则、基于规则的解释、尚需实机核实的部分分开。图片中的宣传内容不自动等于所有渠道的实际开局；“收入”均指游戏内所得；SLG 在本文指长期建城、联盟组织与地图争夺组成的策略玩法。','fact')

economy = '''<h3>1. 先跟着一名普通成员算账</h3>
<p>想象一名不追求本服第一、但愿意稳定上线的成员。他采集资源、推进建设、参加联盟活动，战斗后又要治疗和补兵。单看每次领奖，他总在“赚钱”；可如果治疗和恢复把所得全部用掉，他只是回到上一场战斗前，并没有更接近下一次升级。</p>
<p>因此经济的首要问题是：<strong>玩家做完维持现状的事，还剩多少用于成长？</strong>这比背包总价值或总战力上涨更能解释普通玩家是否愿意继续。</p>
<figure class="diagram resource-split"><h4>同一项基础资源，可能面对两种用途</h4><div class="rally-result">个人库存中，可用于下列用途的基础资源<br><small>每种资源分别记账，具体消耗以客户端为准</small></div><div class="down-arrow">↙　↘</div><div class="account-grid"><div>'''+icon('shield')+'''<h4>恢复损失</h4><p>治疗受伤部队、重新补兵<br>让队伍回到能继续出场的状态</p></div><div>'''+icon('city')+'''<h4>推进成长</h4><p>投入适用的建设、科研或训练<br>让城市或队伍比以前更强</p></div></div><div class="diagram-take"><b>另一本小账：</b>英雄碎片、装备专用材料等进入各自培养，不与上图基础资源混算。恢复占用的是相应资源和时间，不是“所有奖励都先用于治疗”。</div><figcaption>原创资源分配示意图 · 玩家决定何时恢复与成长；不是系统强制的消耗顺序，也没有给出真实数量。</figcaption></figure>
<h3>2. 个人资源与联盟资源要分开看</h3>
<p>个人派兵采集，和联盟用领土覆盖资源节点，是两本不同的账。前者关系到自己的建设与部队，后者服务于联盟建设等集体用途。把“普通成员采集”直接说成“为联盟财政打工”，会误判成员与联盟的关系。</p>'''+refs('S21')+'''
<figure class="diagram accounts"><h4>谁拿到资源，谁决定怎么花？</h4><div class="account-grid">
<div><div class="account-top">个人</div>'''+icon('city')+'''<h4>我的城市与队伍</h4><p>生产／派遣采集／任务／活动／购买</p><div class="down-arrow">↓</div><p><b>进入个人库存</b></p><div class="down-arrow">↓</div><p>建设、科研、训练、治疗<br>以及各自对应的养成</p></div>
<div><div class="account-top">联盟</div>'''+icon('flag')+'''<h4>共同的领土与设施</h4><p>领土覆盖的联盟资源节点等</p><div class="down-arrow">↓</div><p><b>进入联盟资源账本</b></p><div class="down-arrow">↓</div><p>总部、旗帜、联盟科技等<br>具体用途以客户端为准</p></div>
</div><div class="diagram-take">联盟活动与符合条件的礼物，还可能给成员带来个人奖励。但这不等于个人与联盟库存可以自由互转。</div><figcaption>原创机制示意图 · 账本区分依据社区领土资料；没有把资源、兵力、关系地位相加成一个数。</figcaption></figure>
<p>在个人账本里，也不能把所有东西都看成同一种“钱”。肉、木、煤、铁可以很多，某件英雄装备需要的专用材料却仍然不足。<strong>资源总量增加，并不代表眼前最重要的目标更容易完成。</strong></p>'''+table(['玩家卡在哪里','WOS 中对应什么','为什么与付费、社交有关'],[
['缺基础资源','建设、训练和治疗等需求；具体消耗种类依客户端','采集与活动可补充，但重复战争也会持续消耗。'],
['缺完成时间','建设、研究、训练、治疗的等待','联盟帮助和加速道具能缩短部分等待；有资源也未必能马上完成。'],
['缺指定材料','英雄碎片、装备材料、领主成长材料、火晶等不同培养方向','它们通常不能随意互换，活动选择和购买目标因而变得重要。'],
['缺参加机会','活动开放、报名、成员筛选、在线时段','准备了队伍却没获得席位，库存不能变成对应的比赛奖励。']])+'''
<h3 id="income">3. 普通玩家的收入，怎样才算够用？</h3>
<p>普通玩家不一定需要追平带队的重付费者，但需要满足三个条件：能完成自己的下一个目标；参加活动得到的回报值得所花时间；受损后能在可接受的时间里重新参战。如果三条都做不到，继续采集和领奖也可能只是重复劳动。</p>
<p>官方战斗问答显示，不同战斗的伤亡规则不同。例如太阳城战的伤亡先进入医院，超出容量后会死亡。<strong>医院容量不是一个只影响战报的数值，它会改变战败后要花多少资源和时间恢复。</strong>不能把某一种战场的损失比例，套到所有普通成员身上。</p>'''+refs('S03')+'''
<div class="sim" id="income-sim"><div class="mini-label">可操作图解 · 假设示例</div><h4>这轮活动结束后，还剩多少可以升级？</h4><p>只算同一种、且可用于下述用途的假设资源。所有数值均为讲解用，<b>不是 WOS 实际收益或消耗</b>；不把不同材料折算成一笔钱。</p>
<div class="sliders"><label>自己获得的资源 <output id="baseVal">100</output><input id="base" type="range" min="0" max="200" value="100"></label><label>参加联盟额外获得 <output id="allyVal">60</output><input id="ally" type="range" min="0" max="200" value="60"></label><label>治疗与补回损失花掉 <output id="lossVal">40</output><input id="loss" type="range" min="0" max="250" value="40"></label><label>跟上下轮队伍要求还需投入 <output id="gateVal">80</output><input id="gate" type="range" min="0" max="200" value="80"></label></div>
<div class="budget-bars"><div><span>本轮获得</span><div class="bar-track"><i id="incomeBar"></i></div><b id="incomeNumber"></b></div><div><span>恢复消耗</span><div class="bar-track"><i id="lossBar"></i></div><b id="lossNumber"></b></div><div><span>下轮要求</span><div class="bar-track"><i id="gateBar"></i></div><b id="gateNumber"></b></div></div>
<div class="sim-result" aria-live="polite"><b id="balance"></b><p id="balanceExplain"></p></div><button id="resetSim" type="button">恢复示例</button></div>
<p>图中最容易忽略的是最后一条：如果联盟下一轮要求的队伍成长比自己的进步更快，玩家虽然没有亏资源，也会逐渐失去位置。这是“我每天都在玩，为什么越来越没用”的一种可能原因。要证实它，必须拿到同服龄玩家的资源流水、战损和实际参赛记录。</p>
<h3>4. 同样零氪，强盟与弱盟不是同一种收入条件</h3>
<div class="comparison"><article><h4>活跃联盟可能带来的好处</h4><p>更容易凑齐队伍，活动组织更稳定；符合条件的联盟礼物、共同奖励、互助和攻略，可能提高个人成长效率。</p><p>玩家获得的不只是奖励，也包括“我知道该怎么准备，而且有人带我参加”。</p></article><article><h4>收益集中也会反过来抽空弱盟</h4><p>成员为了更好的活动机会迁入强盟，弱盟更难组织活动，留下的人所得更少，于是继续有人离开。</p><p>这是依据机制的推断。社区迁盟个案可说明这种动机存在，不能证明所有服务器都如此。</p>'''+refs('S26')+'''</article></div>
<p>因此“底层玩家有日常奖励”远远不够。还要检查：奖励是否包含他们真正缺的材料；合理出勤能否拿到；拿到后是否被恢复支出吞掉；是否还保留不依附头部联盟也能完成的个人目标。<strong>这四件事决定普通玩家有没有长期留下的经济理由。</strong></p>
<div class="bridge">经济解释了“合算不合算”。但同样合算的两个联盟，玩家为什么只愿意留在其中一个？下一部分看人与人之间的关系。</div>'''

social = '''<h3>1. 同一个联盟，需要不同理由留下的人</h3>
<p>有的玩家主要喜欢建城和聊天，有人喜欢按时参加集结，有人愿意整理攻略、招募和谈判，也有人愿意花很多钱成为主力。付费额、在线时间、是否爱打架、是否会组织人，是不同的事。</p>
<p>所以“玩家生态位”在本报告里只指一个具体问题：<strong>这名玩家做了什么，让其他人希望他下次还来？他又从中得到了什么？</strong>它不是 WOS 客户端的一种职业，也不能只按付费金额的高低划分。</p>'''+table(['他想得到什么','更容易承载这种需求的内容','他给其他人什么','什么会让他离开'],[
['轻松成长、熟悉的人陪伴','城内经营、装饰、日常聊天；Daybreak Island 岛屿系统有装饰与繁荣度成长','日常回应、轻度帮助、群体氛围','所有活动都变成强制出勤，自己的节奏不被接受。'],
['稳定队伍与成长回报','联盟狩猎、共同防守、集结','按时加入、兵力、合适的队伍配置','总拿不到席位，或者战损与时间成本超过回报。'],
['赢一场具体的比赛','限时联盟战场、目标争夺','出兵、占点、支援、执行指令','数值差大到任何判断都无法改变局部结果。'],
['组织与决策的成就','活动排班、招募、外交、城堡与迁服协商','知识、协调、处理冲突','管理工作越来越多，没有替班者，自己反而没时间玩。'],
['高投入能改变局势、被认可','关键集结、驻防、跨服争夺','承担关键队伍与稳定出场','没有对手、没有队友，或只被当成付钱和带队的工具。']])+refs('S07','S08','S09','S11','S16','S17')+'''
<h3 id="friendly">2. 联盟内的友善，如何从“小帮助”变成共同经历？</h3>
<p>一次联盟帮助的好处在于，施助者成本较低，接受者能看到等待减少。这提供了一个简单的相处起点：对方的存在让我更顺利。共同狩猎和防守进一步把关系从“有人给我福利”推进到“我们一起做成了这件事”。官方产品描述将联盟与成长、治疗支持联系在一起；实际能否记住彼此，还要观察真实互动。</p>'''+refs('S01','S07','S08')+steps('友善关系如何逐步变具体',[
('clock','帮我省下一点等待','我申请帮助，成员回应；第一次知道这个联盟能改善我的处境。'),
('people','和同一批人参加活动','一次次加入队伍、配合出兵，名字开始对应到可靠的人。'),
('shield','在关键时刻互相支援','共同防守或补员，使“领福利”变成“我也帮到了你”。')], '依据合作规则解释可能形成的关系；不代表每个联盟都会友善，也不是一段已录制的玩家经历。')+'''
<p>这里有一个重要差别：系统发放联盟奖励，并不等于成员已经成为朋友。奖励只能提供相遇的理由；重复配合、公平分配、错误发生后如何对待对方，才决定关系能否留下。</p>
<h3 id="roles">3. 用集结看清：高战与普通成员怎样互相需要</h3>
<p><b>集结</b>就是由一名玩家发起，其他成员把部队加入同一支进攻队伍。官方问答写明：集结使用发起者的 9 个英雄技能，同时纳入成员的 4 个主英雄第一技能。这里的“4 个”是整体选入的数量，<strong>不是每名加入者都额外提供 4 个技能</strong>。驻防则取属性加成最高的玩家作为防御加成来源，并激活其他驻防成员的 4 个主英雄技能。</p>'''+refs('S03')+'''
<figure class="diagram rally"><h4>一支集结队伍，不是很多份相同的个人战力</h4><div class="rally-grid"><div class="rally-role">'''+icon('flag')+'''<b>发起者</b><p>提供发起者的英雄技能<br>承担关键带队职责</p><strong>9 个技能</strong></div><div class="join-mark">＋</div><div class="rally-role">'''+icon('people')+'''<b>加入的成员</b><p>贡献兵力和队伍配置<br>成员技能中选入一部分</p><strong>共 4 个主英雄第一技能</strong></div></div><div class="down-arrow">↓</div><div class="rally-result">组成同一支队伍 → 发起攻击 → 成员继续补兵与配合</div><figcaption>原创机制示意图 · 集结技能结构据官方 Combat FAQ；不表示胜率、所有属性继承规则或每名成员必被选中。</figcaption></figure>
<p>这解释了为什么普通成员不必和带队者一样强，也可能具有作用：他能够提供所需兵力、按约定到场、使用正确配置、持续补位。与此同时，如果高战一人就足以包办所有事情，成员容易觉得自己只是观众；如果普通成员每次都要付出过重损失，合作也会变成单方面索取。具体互补程度必须用实际战报验证，不能凭“有集结功能”就认定成立。</p>
<h3 id="map">4. 大地图把邻居变成盟友，也把目标变成争夺</h3>
<p>地图在这里有两种社交作用：一是让盟友聚居，降低相互支援和组织活动的困难；二是把设施、要塞和太阳城等有价值的目标摆在各组织之间，产生“谁来占、谁能守、能否谈判分配”的问题。地图不是背景布，它决定哪些组织会反复碰面。</p>
<figure class="diagram map-diagram"><h4>联盟聚居、目标准入与炮塔支援</h4><div class="map-pan"><svg viewBox="0 0 760 420" role="img" aria-labelledby="map-title map-desc"><title id="map-title">联盟聚居、领土连接和城堡炮塔的关系示意</title><desc id="map-desc">左侧联盟城市聚居，旗帜连接设施；要塞以报名和时间窗争夺，不能推定都需连旗；右侧炮塔攻击敌方控制的太阳城。</desc><defs><marker id="map-arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8" fill="#b4623e"/></marker></defs>
<rect x="20" y="40" width="270" height="250" rx="20" fill="#dfede7" stroke="#7aab97" stroke-dasharray="7 5"/><text x="45" y="75" class="map-title">盟友聚居与领土</text><use href="#i-city" x="40" y="105" width="55" height="55"/><use href="#i-city" x="125" y="105" width="55" height="55"/><use href="#i-city" x="205" y="105" width="55" height="55"/><text x="45" y="190">城市靠近，便于组织与支援</text><use href="#i-flag" x="65" y="215" width="48" height="48"/><path d="M115 240H330" stroke="#4d8e72" stroke-width="4"/><rect x="330" y="207" width="110" height="65" rx="10" fill="#dbe8d1"/><text x="360" y="245">设施</text><text x="302" y="305" font-size="17">此类目标要求领土连接</text>
<rect x="325" y="58" width="160" height="85" rx="12" fill="#ece4d5"/><text x="347" y="92" class="map-title">要塞／据点</text><text x="341" y="120" font-size="17">报名＋争夺时段</text>
<rect x="555" y="180" width="170" height="100" rx="16" fill="#e4be91"/><text x="587" y="224" class="map-title">太阳城</text><text x="580" y="253" font-size="17">驻防与补员</text><rect x="573" y="55" width="132" height="58" rx="10" fill="#ebd7ca"/><text x="609" y="91">炮塔</text><path d="M639 117V172" stroke="#b4623e" stroke-width="4" marker-end="url(#map-arrow)"/><text x="501" y="335" font-size="17">炮塔可攻击敌方城堡驻军</text><text x="501" y="361" font-size="17">同盟同时占有时不打己方</text>
<text x="30" y="385" fill="#60777c" font-size="17">关系示意；距离、朝向、位置与数量均不还原实机地图。</text></svg></div><figcaption>原创机制示意图 · 设施连接据 S04，城堡与炮塔据 S05，要塞报名据 S06；手机可横向查看。</figcaption></figure>'''+refs('S04','S05','S06','S21')+'''
<p>三类目标不能混成同一种占地规则。设施要求领土连接；要塞强调报名和争夺时段；城堡周边还存在行军减速与炮塔伤害。炮塔被持续占领越久，攻击间隔越短。因此一次争夺可以拆出带队、抢塔、守城、补员等职责，而不只是所有人冲同一个点。</p>'''+refs('S05')+'''
<h3 id="conflict">5. 联盟间对抗，最后会进入“谁制定规则”</h3>
<p>赢下太阳城后，联盟领袖可安排执政官；执政官能够分配职务并通过技能提供加成。战斗结果因而不只是一张榜单，也影响全服如何协调活动和分配权力。此前的对手，在跨服共同目标出现时可能暂时合作；合作结束后，又可能围绕职位和奖励产生争议。</p>'''+refs('S05','S13')+'''
<p>玩家常讨论的 NAP，是联盟间约定的不互攻协议。它可以减少内耗，也可能固化强盟地位；轮流执政、学院联盟、禁止攻击采集等做法也属于玩家治理，不能写成全服统一的系统规则。评估时既要听管理者怎么解释，也要看受规则约束的普通成员有没有参与意见、退出或更换组织的余地。</p>
<p><strong>社交的健康不只看聊天热闹。</strong>还要看奖励是否公平、失误者是否被羞辱、干部能否休息、主力缺席时是否有人接班。没有这些条件，再多共同活动也可能把友善关系变成压力。</p>
<div class="bridge">这些关系不应在新手第一天全部压给玩家。下一部分把已知系统按负担变化串起来，并区分可解释的承接逻辑与尚待核实的教学顺序。</div>'''

progression = '''<h3 id="acquisition">1. 买量先卖一个看得懂、能动手改善的局面</h3>
<p>“冰雪里的人需要温暖与食物”，不要求用户先理解联盟、兵种和服务器政治。玩家先看到缺口，再看到一个能改善局面的动作。这个入口的价值，是让尚未决定玩长期战争游戏的人，也能理解眼前目标。</p>
<p>本次查阅的美区官方商店使用了捕鱼、搬运、售卖与扩建的展示图，官网仍展示熔炉升级等冰雪经营表达。两种画面都强调“做一点事，局面就变好”，但操作预期并不完全相同：前者更像直接收集与经营，后者更强调生存压力与建设。</p>'''+refs('S01','S02')+'''
<div class="store-pair"><div>'''+image('official-store-01.webp','官方商店展示图① · 美国区 App Store；本次查阅所见宣传画面。')+'''<p class="image-reading"><b>读这张图：</b>画面把鱼、搬运中的资源、处理点放在同一视野。用户能理解“去收集，再拿回来”的动作，不必先学战争规则。</p></div><div>'''+image('official-store-04.webp','官方商店展示图④ · 美国区 App Store；非本次实机截图。')+'''<p class="image-reading"><b>读这张图：</b>车辆、商品与经营区域使“增加供给、服务更多需求”变得可见。它可以表达扩张，却不能证明这些资源怎样进入 SLG。</p></div></div>
<p><strong>宣传更容易理解，不等于后续战争更容易被接受。</strong>一个为捕鱼和经营点进来的玩家，可能并不愿意被攻击、定时参战或接受指挥。真正需要检查的是同一入口来的玩家，第一次入盟、主动集结、经历损失之后是否继续参与。没有广告后台，本报告不虚构获客成本、点击率或素材占比。</p>
<h3 id="onboarding">2. 前期渐进，应逐步增加三种负担</h3>
<p>新手需要学习的内容、需要配合的人、可能承受的损失，这三种负担最好不要在同一时刻突然增加。“解锁了更多按钮”只是功能变化；“我理解新目标，并愿意承担它”才是体验上的前进。</p>
<p><b>下图是依据 WOS 已知系统推演的承接逻辑，也是评估前期是否顺畅的方法；实际教学顺序与玩家情绪尚待连续录屏核实。</b>其中“应当怎样安排”属于策划判断，不写成已经验证的产品行为。</p>
<div class="journey">
<article><span>起点</span><h4>先完成一件能看见结果的小事</h4><p>经营或生存入口里，解决眼前供给问题、完成建设，建立“我的动作有用”的感觉。这里应先让玩家理解产出和用途。</p><em>失败信号：只跟着提示点击，不知道城市为什么变好了。</em></article>
<article><span>积累</span><h4>从立刻完成，走向等待与计划</h4><p>中心建筑、英雄和队伍成为持续目标。等待出现时，应当有能理解的短任务或下一步安排，而不是所有方向同时停住。</p><em>失败信号：第一次长等待出现，玩家找不到继续玩的理由。</em></article>
<article><span>合作</span><h4>先体验“别人让我更顺利”</h4><p>联盟帮助和共同活动让陌生人带来实际好处。玩家先学会加入与配合，再逐渐理解自己对队伍的作用。</p><em>失败信号：虽然入盟，却从没主动帮助或再次参加活动。</em></article>
<article><span>竞争</span><h4>再理解“我们为什么要争这个目标”</h4><p>设施、城堡或战场让此前的成长有了共同用途。此时必须解释目标、角色和损失；不能仅靠一个出征按钮完成战争教学。</p><em>失败信号：第一次受损后认为此前努力全白费，或者只因怕被踢而参战。</em></article>
<article><span>长线</span><h4>形成自己的参与节奏</h4><p>有人成为带队者，有人稳定补兵，有人做组织工作，也有人以经营和轻社交为主。不是所有人都必须变成战争核心。</p><em>失败信号：只能用不断提高战力证明价值，其他贡献没有位置。</em></article>
</div><p class="caption">原创阶段示意 · 按目标与责任变化组织，不是当前客户端逐分钟教程，也不是统一开服天数表。</p>
<h3 id="handoff">3. 副玩法接到 SLG，关键是“前面玩的是否还算数”</h3>
<p>用英雄和城市举例：玩家此前养过英雄、推进过城市，后面如果能够带着这些成果参加出征和集结，就比较容易理解“不是换了一个完全无关的游戏，而是原来的积累有了新用途”。这仍不足以自动让他喜欢战争，但至少减少了“之前白玩”的感觉。</p>'''+refs('S03')+steps('判断承接是否成立，看这三个连续问题',[
('city','我原来在乎什么？','救居民、经营扩张、培养喜欢的英雄，还是打赢一关？'),
('people','新玩法有没有用到它？','原来培养的对象或成果，能否在第一次合作中被感知？'),
('flag','我为何愿意再参加？','拿到有用的奖励、帮助了队友、赢下目标，还是只是教程强制？')], '分析方法示意。当前商店捕鱼循环与主城资产怎样连接，尚缺连续实机证据。')+'''
<p>不能只用“打开了世界地图”证明承接。更有价值的节点是：玩家第一次自主加入队伍、第一次知道自己帮到了谁、第一次在没有强制提示时回来参加。同样，也不能把“没有变成高强度玩家对战的参与者”全算失败；只要普通成员有稳定角色与回报，他仍是联盟的一部分。</p>
<h3 id="cadence">4. 长期节奏要分清：人变强、服务器开放、活动轮换</h3>
<p>WOS 的“渐进”并不在新手期结束。它还包括已有玩家不断培养、服务器到一定进度才开放更多内容，以及同类活动反复举办。这三件事同时发生，不能统称为“新赛季”。</p>
<div class="clock-lanes"><div><b>个人成长</b><span>建设城市</span><i>→</i><span>培养英雄与装备</span><i>→</i><span>承担更多职责</span></div><div><b>服务器进度</b><span>满足服龄条件</span><i>→</i><span>开放新成长层／英雄代际</span><i>→</i><span>目标继续向前</span></div><div><b>活动周期</b><span>报名／准备</span><i>→</i><span>集中战斗</span><i>→</i><span>结算／恢复，再来一轮</span></div></div>
<p class="caption">原创时间关系示意 · 三条线并行，不按图中的等距排列推断真实时间。</p>
<p>例如官方装备晋升说明把服龄条件和已有装备培养条件放在一起；社区英雄目录又按代际组织内容。这说明长期目标会分批开放，<strong>不等于主城、英雄与装备会在全局赛季结束时清零</strong>。活动币是否回收、榜单何时重置，需要逐个活动查规则。</p>'''+refs('S19','S22')+'''
<h3>5. 战争要有准备、兑现和恢复，不能只把强度越堆越高</h3>
<p>联盟狩猎、共同防守、限时战场、城堡与跨服，给玩家不同规模的共同目标。这些内容并非所有人严格按同一顺序体验；真正需要逐步控制的是责任、损失和组织规模，而不是强行排一个统一的活动解锁列表。</p>'''+steps('一轮战斗的完整节奏',[
('coin','提前准备','成员安排资源，干部解释日历、队伍与分工。'),
('war','集中行动','按计划加入、占点、支援，把此前成长用于共同目标。'),
('gift','结算与复盘','成员拿到回报，也要理解谁做了什么、为什么输赢。'),
('shield','恢复到能再参加','治疗、补充、休息；决定下一轮是否还有完整队伍。')], '概括周期关系。跨服赛事 SvS 的公开历史索引有准备、战斗与救治结构，但本次未确认其现行精确时长或比例。')+refs('S12')+'''
<p>不同战场的恢复方法会改变参与压力。较早的 Foundry（限时联盟战场）官方说明中，玩家可以离场治疗，再返回需等待 12 分钟，一场持续 1 小时。这里有一部分代价表现为“这段时间不能在场帮助队友”，不同于持续大地图上的永久损失。参数以当前活动 UI 为准，不能由此推断所有联盟赛事都无损。</p>'''+refs('S10')+'''
<p>还要把活动放在同一张日历里看。一次活动只需一小时，不代表玩家一周负担很轻；几个活动都要求固定时段，可能挤压工作、休息和自由经营。Canyon Clash 这一联盟战场的官方说明提供两个军团和不同时段，是扩大参与机会的一个具体做法，但仍需看不同时间上线的成员是否拿得到相近的成长机会。</p>'''+refs('S11')+'''
<div class="bridge">渐进让玩家理解新的目标，也逐步暴露新的困难。商业化就在这些具体困难与愿望中发生，而不是独立于玩法的一张礼包表。</div>'''

monetization = '''<h3>1. 先问玩家想完成什么，再看商品卖什么</h3>
<p>同一名玩家在不同阶段付费，理由可能完全不同。刚开始，他想让建设更顺；稳定参加活动后，他想补上队伍短板；成为带队者后，他可能希望关键战斗中不辜负成员期待。这里只是在解释可能的付费动机，不把它冒充实际付费分群或收入占比。</p>
<p>WOS 存在内购与官方商店入口，但各地区的首充、周期奖励和礼包内容会变化。分析时应把“商品功能”与“当期价格”分开：前者解释为什么有人愿意买，后者需要客户端与商店的最新样本。</p>'''+refs('S01','S27')+table(['玩家当下的问题','商品可能提供的价值','在游戏中怎样感知到结果','做过头会怎样'],[
['还想继续建设，却卡在等待或资源','加速、资源与便利','当前建设更快完成，能够推进下一步','如果所有路线都被刻意堵住，玩家会觉得付费只是解除阻挠。'],
['每天都玩，希望预算稳定','按日或按阶段领取的长期价值','每天有可预计的进度，计划下一目标','领取变成负担；漏一天就觉得此前购买被浪费。'],
['希望一支队伍有明确长处','定向英雄、装备与专用材料','在指定活动或战斗中看到队伍改善','所有培养方向都同时要钱，有限预算无法形成可识别的优势。'],
['临近活动门槛或名次','当期可用的成长与加速','更接近目标奖励、排名或备战要求','为了本期投入太多，下期更新又很快使它失去价值。'],
['承担关键带队职责','较高完成度的养成与后续上限','能在重要争夺中带领队伍发挥作用','本服其他人失去对抗和参与空间，最后只剩数字。']])+'''
<p>外观与装饰还可满足表达、收藏和被记住的需求，但不能未经逐件核验，就把所有外观都称为“纯装饰”。Daybreak Island 的装饰与繁荣度本身就是成长关联的例子。</p>'''+refs('S16','S17')+'''
<h3>2. 为什么活动会让一份材料变得更值得此刻使用？</h3>
<p>一份材料平时可以用于成长；当某项活动恰好把对应消耗计入积分，它就可能同时带来成长、阶段奖励或名次收益。玩家因而要决定“现在用，还是等那个时间窗”。这是活动影响消费节奏的原因之一，不需要假设玩家只被限时倒计时驱动。</p>
<div class="comparison"><article><h4>现在升级</h4><p>立即获得成长，可以更早改善日常或队伍表现。</p><div class="diagram-take">好处更早兑现，但可能错过后续同类消耗的活动奖励。</div></article><article><h4>等计分时再升级</h4><p>可能同时得到培养结果与活动回报，甚至支持共同备战目标。</p><div class="diagram-take">等待期间成长反馈推迟；若长期被要求囤积，个人目标容易被压住。</div></article></div>
<p>社区关于“是否一定要把资源留到 SvS”的争论，恰好暴露了个人成长与集体要求之间的矛盾。它说明这种冲突存在，但不能推断多数玩家都有同样感受。各活动究竟计算什么消耗，仍需按当期规则核实。</p>'''+refs('S25')+'''
<h3 id="whales">3. 大超 R 的“付费释放”，就是买来的成长有地方发挥</h3>
<p>“大超 R”在这里指相对同服、同成长阶段投入极高的玩家，不是某个固定金额。所谓付费释放，不是让他把更多钱花完，而是<strong>他花钱获得的成长，能在游戏里产生明确、被本人和他人感知的作用。</strong></p>
<p>前面已经解释了<a href="#roles">集结与驻防的分工</a>。把它放进一次城堡争夺，就能看懂商业价值：高战负责关键队伍，其他成员加入、补充兵力，另一部分人争夺炮塔或执行支援；如果关键队伍因此更有机会守住目标，高投入便有了团队层面的意义。这里说的是规则提供的可能性，不能省略实际战报就宣称每次付费都会改变胜负。</p>
<figure class="diagram whale-scene"><h4>同一场争夺，比较两种情况</h4><div class="comparison"><article><div class="scene-badge">情况 A：关键带队者缺席</div>'''+icon('people')+'''<p>成员到场，兵力准备好了。</p><div class="down-arrow">↓</div><p>需要替代队伍承担攻击或防守。</p><div class="question">该看什么？<br><b>能否继续争夺，哪里明显吃力？</b></div></article><article><div class="scene-badge">情况 B：关键带队者出场</div>'''+icon('flag')+'''<p>较高培养的队伍加入组织计划。</p><div class="down-arrow">↓</div><p>成员继续填兵、补位、抢塔。</p><div class="question">该看什么？<br><b>改变了哪些结果，队友还做了什么？</b></div></article></div><figcaption>原创对照示意 · 用于解释“付费成长如何发挥作用”的观察方法；不是两场真实战斗，也没有保证 B 一定胜利。</figcaption></figure>
<p>为什么只增加战力上限还不够？如果没有愿意参战的对手，他难以检验自己有多强；如果队友只是旁观，个人投入缺少共同经历；如果胜负与贡献没人看得懂，认可也难产生。排行榜、城堡、集结和跨服提供的是不同展示场景，不能用一个“荣誉感”词汇全部带过。</p>
<p>反过来，普通成员也必须得到东西：成长回报、自己的贡献、一起赢过一场的记忆。如果他们只承担损失、出勤和被责备，重付费者身边的人会越来越少。<strong>因此普通玩家能否持续参战，是大额付费价值的一部分。</strong>这正是经济、社交与商业化要放在同一份分析里看的原因。</p>
<h3>4. 长期付费空间来自分批开放的目标，也伴随旧投入贬值风险</h3>
<p>官方装备晋升说明要求服务器达到一定开放进度，并要求英雄装备达到强化 100 级、装备精炼（官方英文 Mastery）10 级。页面没有给出适用于全服的统一开放天数。秘银另有装备赋能用途。这类成长层让接近旧目标的玩家继续有事可做，也使收入中的关键材料需求发生变化。</p>'''+refs('S18','S19','S20')+steps('成长上限延长了付费目标，但不能无限加速',[
('city','先完成已有培养','玩家知道自己正在接近一个明确目标。'),
('gift','再开放后续目标','新材料或新层级给成熟账号继续投入的方向。'),
('war','旧投入仍要能使用','此前培养仍能参与活动，玩家才不容易觉得努力被抹掉。')], '解释长期成长与商业化的关系，不是具体版本的完整养成顺序。')+'''
<p>更新太慢，头部玩家可能失去目标；更新太快，旧投入很快失去竞争力，普通成员也更难追上参战要求。因此要同时看：新目标带来多少新选择；旧队伍还能用于哪些活动；不追加预算的人能否保留一个有用角色。不能只用当期付费峰值判断更新成功。</p>
<div class="bridge">商业化最终依赖前三条线：成长值得继续、同伴仍然需要我、后面还有理解得了且愿意参加的目标。</div>'''

ecology = '''<p>把四条线合起来，WOS 的主要结构可以表述为：<strong>经济让玩家能继续成长；社交让成长和具体的人发生关系；渐进让他们逐步接受更大的责任；商业化让一部分人更快、更深地完成目标，而这些目标又需要整个联盟来兑现。</strong></p>'''+steps('四条线相互支持时',[
('coin','经济能持续','普通成员参与后仍有成长，不会每战都被打回原点。'),
('people','社交有分工','带队、补兵、组织和照顾新人都有被需要的地方。'),
('flag','目标逐步扩大','从个人经营到共同活动，再到更大规模的争夺。'),
('gift','付费发挥作用','投入有明确使用场景，同时其他人仍愿意留在场上。')], '整体因果解释；不是发行方公布的经营模型。')+'''
<h3>目前公开资料能确认什么？</h3>
<p>截至本次查阅，官方商店仍展示经营入口和持续更新，帮助中心包含多种联盟赛事、后续成长、迁服与合服。可以确认产品在持续提供个人目标、共同活动和调整竞争环境的工具。不能据此确认每个服务器的人口、联盟关系或付费分布都健康。</p>'''+refs('S01','S13','S15')+'''
<p>迁服把“换一群人继续玩”变成可行选择，合服则重新安排人口与对手。官方将活跃与进度列为合服考虑因素；迁服对超过目标服战力上限的玩家使用特殊邀请。这些规则说明高战流动与人口分布需要管理，但不证明它们一定解决霸服：也可能是原服流失了主力，新服开始新的治理冲突。</p>'''+refs('S14','S15')+'''
<p>Sensor Tower 的 2026 年 6 月收入榜把 WOS 列在首位；较早的 2024 年 7 月报告给出过十亿美元累计毛收入估算里程碑。它们说明特定口径下的商业规模，<strong>不能证明 2026 年 10 月每个服务器都健康，也不能当作发行方净利润或全渠道实时流水。</strong></p>'''+refs('S23','S24')+'''
<h3>四条线最容易一起坏在哪里？</h3>'''+table(['观察到的情况','四条线怎样互相影响','要核对什么，才能下结论'],[
['普通成员不再参战','战损或时间成本过高 → 成员只领奖 → 高战缺少队伍 → 共同目标减少','恢复所需时间、缺席理由、参战后的真实净成长。'],
['强盟越来越强，弱盟难以开活动','收益差吸引成员迁盟 → 弱盟组织能力下降 → 差距进一步扩大','各盟实际参加人数与所得，不只看总战力排名。'],
['本服高战没有对手','局部竞争被压平 → 战争失去悬念 → 付费成长缺少检验场景','跨服是否提供可竞争对手，败者是否还愿意回来。'],
['干部离开后活动迅速停摆','排班、教学和外交集中在少数人 → 组织断档 → 普通成员失去收益与关系','谁承担管理工作、能否轮班、核心缺席后的活动完成情况。'],
['新系统越来越多，人却更疲惫','新成长与活动增加 → 时间和材料需求叠加 → 自己想玩的内容被挤走','整周时间安排、活动重叠、放弃内容与退出原因。']])+'''
<p>因此我的综合判断是：<b>公开规则能看出 WOS 仍在围绕联盟经营长期成长与竞争；生态是否平衡，必须落到具体服龄、联盟和玩家群体。</b>收入成功、活动数量和某个强盟的热闹，都不足以替代这一步。</p>
<h3>如果拿它做参考，真正需要讨论的只有几个关键调节项</h3>
<p>原规范中的 <b>Design Variables</b>，这里翻译成<strong>“改动之后，会明显改变玩家体验的规则”</strong>。它不是再造一组术语，也不等于把所有配置字段列一遍。下面每项都落到 WOS 场景；“调高／调低”是在讨论设计可能性，不声称运营团队实际这样调过。</p>'''+table(['实际改什么','用 WOS 的场景解释','改变后会怎样；怎样判断是否合适'],[
['普通参与者能拿到多少有用奖励','普通成员按时参加共同活动后，所得能否推进下一次真正需要的培养','更多有效回报能让成员继续成长；过少则可能只剩高战在玩。对照参与成本与关键材料进度，不能只数奖励道具种类。'],
['打一场后需要多久恢复','同一成员参加一次争夺，之后何时能补回并再次出兵','恢复更慢，战斗会更慎重，也更可能错过下一场；更快则减轻退出压力。看败者后续参加，而不是只看本场在线。'],
['高战需要队友配合到什么程度','集结、补员、炮塔与支援中，普通成员的行动还有多大作用','互补更多，双方更需要彼此；高战能包办一切，队友可能变成观众。用主力或成员缺席的具体战报对照。'],
['下一层竞争何时、以多大压力出现','新手第一次面对别人攻击，以及成熟成员从本服争夺走向跨服','过早过强，玩家还没理解就受损；一直没有新挑战，又会无事可做。看首次损失后的行为与是否主动再次参加。'],
['新成长目标多久开放，旧投入能用多久','新装备层或英雄代际到来后，旧队伍是否仍有可参与的活动','开放过快容易产生贬值和追赶压力；过慢头部可能没目标。看旧队伍使用、预算变化与普通成员角色是否保留。']])+'''
<p>可借鉴的是这些因果关系：先让合作值得参与，再让成员有用，再让付费成长通过集体行动发挥作用。需要重新验证的是目标用户对战争损失、固定出勤和数值差的接受度。只照搬熔炉、联盟、城堡与礼包，不能保证产生同样结果。</p>'''

method = '''<p>本文继续以你指定的 <code>D:/charlie/Dobe/spec/core-design-thinking-spec.md</code> v1.7 为分析依据。它要求读者能想象玩家处境，能理解原因，能指出哪些规则会改变体验。<b>这些要求用于检查整篇 WOS 分析，不再变成每个小节都重复填写的表格。</b></p>'''+table(['规范要求回答的事','在本报告哪里回答','目前还缺什么'],[
['玩家会经历什么变化','四条主线里的玩家场景：成长、配合、争夺和投入发挥作用','这些是有规则依据的体验解释，不等于所有玩家真实情绪。'],
['凭什么相信这种体验存在','官方规则与商店画面，正文标明出处；图解说明关系','连续实机、真实聊天与访谈尚未取得，不能宣称完整体验验证完成。'],
['为什么会产生这些结果','资源去向、集结分工、地图目标、阶段流程和付费使用场景图','实际影响程度需账号、战报及活动样本。'],
['改什么会明显改变体验','综合判断末尾的五项具体调节规则','需要用实际数据验证，不能把设计推断当成运营结果。']])+'''
<details class="research" open><summary>把尚未回答的问题，转成下一轮可采集的证据</summary>'''+table(['主线','下一轮最有价值的材料','它要回答什么'],[
['经济','同服龄、不同联盟的普通账号，至少一轮完整活动的分资源流水、战损与参赛记录','所得是否用于真正需要的成长；强弱盟差距与恢复成本有多大？'],
['社交','一场集结／城堡战的完整录像、队列、战报，加上高战、普通成员和干部各自的说明','谁做了什么；谁的行动改变了结果；未被表扬或拿不到回报的人是谁？'],
['渐进','当前渠道新账号从广告承诺对应玩法到主城、入盟、首次自主合作与首次损失的连续记录','哪些目标和成果真的接续；玩家在哪一步主动接受或拒绝后续内容？'],
['商业化','当前商品与价格样本、购买前目标、购买后的使用场景和玩家访谈','购买解决了什么；付费结果有没有被感知；是否挤压了队友与对手的参与空间？']])+'''</details>
<p>图解全部是原创说明图，引用了已知规则或明确标为假设；不还原实机界面、地图坐标或真实战斗。官方商店图与官网宣传图另外标注。未获得的收入、转化、留存、付费占比和全服人口数据不补写成精确结论。</p>
<p>旧版的 20 章资料没有继续作为阅读框架；本次将问题归并到四条主轴，同一机制尽量只解释一次。来源快照与上一版文件保留，便于之后补证和复查。</p>'''

source_html = '<p>资料于 2026-10-15 查阅。官方规则页的更新时间不等于所有地区的客户端都已一致；较早规则与历史索引的限制写在对应条目。自动抓取结果另外记录，23 项成功，2 项证书错误、2 项访问限制；没有绕过限制。</p><ol class="sources">'+''.join(f'<li id="src-{s["id"]}"><span>{s["id"]} · {escape(s["type"])}</span><a href="{escape(s["url"],quote=True)}" target="_blank" rel="noopener noreferrer">{escape(s["title"])} ↗</a><p>{escape(s["note"])}</p></li>' for s in SOURCES)+'</ol>'

CSS = '''
:root{--ink:#213b40;--muted:#5d7377;--green:#146b5a;--blue:#326f8a;--gold:#b67c3a;--paper:#f5f5f0;--line:#d3ddd8}*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:110px}body{margin:0;color:var(--ink);background:var(--paper);font:16px/1.9 "Microsoft YaHei","PingFang SC",system-ui,sans-serif}a{color:#1d6b81;text-underline-offset:4px}p{margin:13px 0}h1,h2,h3,h4{line-height:1.45;margin:0}h1{font-size:clamp(34px,4.2vw,62px);letter-spacing:-.035em}h2{font-size:clamp(29px,3vw,39px);letter-spacing:-.02em;margin:8px 0 18px}h3{font-size:23px;margin:42px 0 16px;scroll-margin-top:115px}h4{font-size:18px}strong{color:#105e50}button,input{font:inherit}button{background:#fff;border:1px solid var(--line);border-radius:7px;padding:7px 13px;cursor:pointer;color:var(--ink)}button:hover{background:#e5efea}code{font:13px/1.8 monospace;overflow-wrap:anywhere}header{background:#153c3e;color:#fff}header .hero{max-width:1440px;margin:auto;padding:60px 6% 48px;display:grid;grid-template-columns:1.3fr .9fr;gap:48px;align-items:center}.eyebrow{color:#9dd1bd;font-size:12px;letter-spacing:.18em;margin-bottom:24px}header .tagline{font-size:21px;color:#cce4db;margin:22px 0 15px}header p{color:#b8d4cc;font-size:15px}header .official{margin:0}header img{width:100%;border-radius:13px}header figcaption{color:#bed4ce;font-size:12px}header a{color:#cae8dd}.meta{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}.meta span{border:1px solid #557c70;border-radius:25px;padding:3px 10px;font-size:11px}.layout{max-width:1510px;margin:auto;padding:32px 4.2% 65px;display:grid;grid-template-columns:210px minmax(0,1fr);gap:44px}.sidebar{position:sticky;top:20px;align-self:start;max-height:calc(100vh - 40px);overflow:auto;font-size:13px}.sidebar .nav-label{font-size:11px;color:var(--muted);letter-spacing:.1em;margin-bottom:12px}.sidebar a{display:block;text-decoration:none;padding:11px 12px;color:#48615f;border-left:3px solid transparent;line-height:1.5}.sidebar a.core{font-size:18px;font-weight:700;padding-top:14px;padding-bottom:14px}.sidebar a.active{border-color:var(--green);background:#e4ece4;color:#0e6550}.sidebar small{display:block;font-size:11px;font-weight:400;color:#6a817a;margin-top:5px}.sidebar .nav-secondary{margin-top:20px;border-top:1px solid var(--line);padding-top:10px}.toolbar{display:flex;flex-wrap:wrap;gap:8px;position:sticky;top:0;z-index:5;background:#f5f5f0f2;padding:10px 0;border-bottom:1px solid var(--line);backdrop-filter:blur(8px)}.toolbar input{min-width:140px;flex:1;padding:8px 12px;border:1px solid var(--line);border-radius:7px}.search-status{width:100%;font-size:12px;color:var(--muted)}main{min-width:0}section{padding-top:32px;margin-bottom:56px;border-bottom:1px solid var(--line);padding-bottom:40px;scroll-margin-top:104px}.section-label{font-size:12px;font-weight:700;letter-spacing:.1em;color:var(--green)}.lead{font-size:20px;line-height:1.7;color:#506b68;margin:0 0 26px}.opening{font-size:19px}.axes{display:grid;grid-template-columns:1fr 1fr;gap:15px;margin:26px 0}.axes a{display:block;background:#fff;border:1px solid var(--line);border-top:4px solid var(--green);padding:23px;border-radius:9px;text-decoration:none;color:var(--ink)}.axes a:nth-child(2){border-top-color:var(--blue)}.axes a:nth-child(3){border-top-color:var(--gold)}.axes a:nth-child(4){border-top-color:#8c647c}.axes span{font-size:13px;font-weight:700;color:var(--green)}.axes h3{font-size:20px;margin:10px 0}.axes p{font-size:14px;color:var(--muted);margin:0}.note{padding:20px 23px;border-left:4px solid var(--green);background:#e6eee7;border-radius:7px;margin:25px 0;font-size:14px}.note p{margin:7px 0 0}.note.fact{background:#e6eff1;border-color:var(--blue)}.refs{font-size:11px;white-space:normal;margin-left:3px}.refs a{white-space:nowrap;font-weight:700;margin-right:6px;text-decoration:none}.table-wrap{overflow:auto;margin:22px 0;border:1px solid var(--line);border-radius:8px;background:#fff}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.85;min-width:690px}th,td{text-align:left;vertical-align:top;padding:15px;border-bottom:1px solid #dfe6df}th{background:#e1eae3;color:#335a4b;font-size:13px;min-width:120px}td:first-child{font-weight:700;min-width:145px;color:#275b4a}tr:nth-child(even){background:#f8faf7}figure{margin:25px 0}figcaption,.caption{font-size:12px;color:var(--muted);line-height:1.7;margin-top:12px}.diagram{background:#edf2ec;border:1px solid #cbdccf;border-radius:12px;padding:24px}.diagram>h4{color:#28644d;margin-bottom:22px}.steps{display:flex;gap:20px}.step{background:#fff;border:1px solid #d7e2d8;border-radius:9px;padding:18px;flex:1;min-width:0;position:relative}.step:not(:last-child):after{content:'→';position:absolute;right:-20px;top:43%;color:#4e8871;font-weight:bold;font-size:24px}.step-no{font-size:11px;color:#89a599;position:absolute;right:13px;top:12px}.step>b{display:block;font-size:16px}.step p{font-size:13px;line-height:1.8;margin:10px 0 0;color:#546c61}.icon{display:block;width:54px;height:54px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;color:#4f8a71;margin-bottom:15px}.symbol-bank{position:absolute;overflow:hidden}.account-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}.account-grid>div{background:white;border:1px solid var(--line);border-radius:10px;text-align:center;padding:20px}.account-grid .icon{margin:18px auto 12px}.account-top{font-size:12px;font-weight:bold;color:#47806a;border-bottom:1px solid #dce7dd;padding-bottom:10px}.account-grid p{font-size:14px}.down-arrow{font-size:27px;color:#5c937b;line-height:1.3;text-align:center;margin:8px 0}.diagram-take{padding:13px 16px;background:#dfeadd;border-radius:7px;margin-top:18px;font-size:14px;line-height:1.8}.comparison{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:22px 0}.comparison>article{padding:23px;border:1px solid var(--line);background:#fff;border-radius:9px}.comparison p{font-size:15px}.comparison h4{color:#216450}.bridge{font-size:16px;padding:19px 0 0;border-top:1px dashed #c1d1c4;margin-top:32px;color:#426a5b}.sim{padding:28px;background:#173f43;color:#fff;border-radius:12px;margin:26px 0}.sim .mini-label{font-size:11px;color:#a6d7c7;letter-spacing:.1em;margin-bottom:10px}.sim>p{font-size:13px;color:#c2ddd5}.sliders{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:25px}.sliders label{font-size:14px;line-height:1.6}.sliders output{float:right;color:#f2cb81;font-weight:700}.sliders input{width:100%;display:block;margin:14px 0 4px;accent-color:#8bd1b9}.budget-bars{padding:18px 0}.budget-bars>div{display:grid;grid-template-columns:80px 1fr 38px;align-items:center;gap:12px;font-size:12px;margin:12px 0}.bar-track{height:13px;background:#ffffff16;border-radius:7px;overflow:hidden}.bar-track i{display:block;height:100%;background:#80cbb5;transition:width .15s}.budget-bars>div:nth-child(2) i{background:#e39e73}.budget-bars>div:nth-child(3) i{background:#cab2de}.sim-result{background:#ffffff12;border-radius:8px;padding:20px;margin-bottom:16px}.sim-result>b{font-size:22px;line-height:1.5}.sim-result p{font-size:14px;margin-bottom:0}.rally-grid{display:grid;grid-template-columns:1fr 35px 1fr;gap:15px;align-items:center}.rally-role{padding:22px;background:#fff;border:1px solid var(--line);border-radius:10px;text-align:center}.rally-role .icon{margin:0 auto 15px}.rally-role p{font-size:14px}.rally-role>strong{display:block;background:#e4eee0;border-radius:5px;padding:6px 8px;font-size:14px}.join-mark{font-size:30px;text-align:center;color:#478568}.rally-result{text-align:center;padding:18px;background:#d9e7d5;border-radius:7px;font-weight:bold}.map-pan{overflow:auto}.map-pan>svg{display:block;min-width:650px;width:100%;height:auto}.map-pan text{fill:#36564c;font-family:"Microsoft YaHei",sans-serif;font-size:19px}.map-pan .map-title{font-weight:bold;font-size:20px}.map-pan use{fill:none;stroke:#487e66;stroke-width:2.5}.store-pair{display:grid;grid-template-columns:1fr 1fr;gap:25px;max-width:760px;margin:26px auto}.store-pair .official{margin:0}.store-pair img{display:block;max-height:480px;object-fit:contain;width:100%;background:#e1edf0;border-radius:10px;border:1px solid #cadbdc}.image-reading{font-size:14px;padding:15px;background:#e9eff0;border-radius:8px}.journey{border-left:3px solid #a2bca4;margin:28px 0 0 10px;padding-left:25px}.journey article{position:relative;background:white;border:1px solid var(--line);padding:20px 24px;border-radius:10px;margin-bottom:16px}.journey article:before{content:'';position:absolute;left:-33px;top:25px;width:12px;height:12px;border-radius:50%;background:#4d866a;border:3px solid var(--paper)}.journey article>span{font-size:12px;color:#69966e;display:block;margin-bottom:5px}.journey p{font-size:15px}.journey em{font-size:13px;color:#856145;font-style:normal}.clock-lanes{border:1px solid var(--line);background:#fff;padding:20px;border-radius:9px;overflow:auto}.clock-lanes>div{display:grid;grid-template-columns:100px 1fr 18px 1.6fr 18px 1.2fr;min-width:660px;gap:8px;align-items:center;margin:13px 0;font-size:13px}.clock-lanes b{color:#37664d}.clock-lanes span{padding:12px;background:#e8eee5;border-radius:5px}.clock-lanes>div:nth-child(2) span{background:#e5edf2}.clock-lanes>div:nth-child(3) span{background:#f2e8d9}.clock-lanes i{font-style:normal;color:#72907c}.whale-scene .comparison{margin:0}.whale-scene .icon{margin:18px auto 12px}.whale-scene article{text-align:center}.scene-badge{font-weight:bold;color:#3e725a;font-size:15px}.question{background:#edf2e8;padding:14px;margin-top:18px;border-radius:8px;font-size:13px}.question b{font-size:14px;color:#24604b}.research{background:#edf2ec;border:1px solid var(--line);border-radius:8px;padding:15px 18px}.research summary{font-size:16px;font-weight:700;cursor:pointer}.sources{padding-left:23px}.sources li{padding:15px 8px;border-bottom:1px solid var(--line);scroll-margin-top:115px}.sources li>span{display:block;font-size:11px;color:#607a6a}.sources li>a{font-size:14px}.sources li>p{font-size:12px;color:var(--muted);margin:5px 0}.sources li:target{background:#fff1cd}.hidden{display:none}footer{background:#e0e8df;color:#62796b;text-align:center;padding:30px;font-size:12px}a:focus-visible,button:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #bb8839;outline-offset:3px}
@media(max-width:1100px){.layout{grid-template-columns:175px minmax(0,1fr);gap:26px;padding:28px 3%}.steps{flex-wrap:wrap;gap:15px}.step{flex:1 1 40%}.step:after{display:none}header .hero{gap:25px}.axes a{padding:18px}}
@media(max-width:760px){body{font-size:15px}header .hero{display:block;padding:35px 22px}header h1{font-size:37px}header .tagline{font-size:19px}header .hero-visual{margin-top:28px;max-width:490px}.layout{display:block;padding:22px 17px}.sidebar{position:relative;top:0;max-height:none;margin-bottom:20px;display:grid;grid-template-columns:1fr 1fr;gap:4px}.sidebar .nav-label{grid-column:1/-1}.sidebar a.core{font-size:16px;padding:10px}.sidebar .nav-secondary{grid-column:1/-1;display:flex;flex-wrap:wrap;margin-top:8px}.sidebar .nav-secondary a{padding:7px;font-size:12px}.sidebar>a:not(.core){grid-column:1/-1;font-size:12px}.toolbar button{font-size:12px}.toolbar input{font-size:14px}.lead{font-size:18px}.opening{font-size:17px}.axes{grid-template-columns:1fr}.axes h3{font-size:19px}h3{font-size:21px;margin-top:32px}.diagram{padding:17px}.steps{display:block}.step{margin-bottom:12px;display:grid;grid-template-columns:48px 1fr;gap:0 12px;padding:17px}.step .icon{width:42px;height:42px;grid-row:1/3;margin:3px 0}.step p{margin-top:6px}.step-no{display:none}.account-grid,.comparison,.sliders{grid-template-columns:1fr}.account-grid{gap:12px}.account-grid>div{padding:16px}.rally-grid{grid-template-columns:1fr}.join-mark{line-height:1}.rally-role{padding:17px}.map-pan>svg{min-width:650px}.store-pair{gap:13px}.image-reading{font-size:13px;padding:12px}.store-pair figcaption{font-size:11px}.sim{padding:20px}.sim-result>b{font-size:19px}.budget-bars>div{grid-template-columns:70px 1fr 30px;gap:7px}.journey{padding-left:18px}.journey article{padding:17px}.journey article:before{left:-26px}.note{padding:17px}table{font-size:13px}th,td{padding:12px}section{scroll-margin-top:106px;margin-bottom:34px}.whale-scene .comparison{grid-template-columns:1fr}.sources{padding-left:18px}}
@media print{html{scroll-behavior:auto}body{font-size:11pt;background:#fff}.layout{display:block;padding:0}.sidebar,.toolbar,footer,.sim button{display:none}header{background:#e4ece6;color:#173f36}header .hero{padding:20px;gap:20px}header p,header .tagline,header figcaption,header .eyebrow,header a{color:#345d4d}h1{font-size:29pt}h2{font-size:23pt}h3{font-size:17pt}.axes,.account-grid,.comparison{grid-template-columns:1fr 1fr}section{margin-bottom:20px}.hidden{display:block}.diagram,.note,.journey article{break-inside:avoid}.table-wrap,.map-pan,.clock-lanes{overflow:visible}table{min-width:0;font-size:9pt}tr{break-inside:avoid}.map-pan>svg{min-width:0}.steps{display:flex;flex-wrap:wrap}.step{flex:1 1 40%}.sim{background:#e6eeeb;color:#213b40}.sim>p{color:#526b61}.sim-result{background:#d6e3dc}.sliders output{color:#84662e}.clock-lanes>div{min-width:0;font-size:9pt}.store-pair img{max-height:360px}}
'''

JS = '''
const ids=['base','ally','loss','gate'];
function calc(){const v={};ids.forEach(id=>{v[id]=Number(document.getElementById(id).value);document.getElementById(id+'Val').textContent=v[id]});const gross=v.base+v.ally, growth=gross-v.loss, remainder=growth-v.gate;document.getElementById('balance').textContent='可用于成长 '+growth+' ｜ 跟上下轮后剩余 '+remainder;document.getElementById('balanceExplain').textContent=growth<0?'本例中，新增资源不够补回损失，还要消耗旧库存；这样参加活动无法长期维持。':remainder<0?'本例中，玩家确实还在成长，但不足以跟上下轮要求：资源变多，并不代表还能继续承担原来的职责。':'本例中，恢复后还能跟上下轮要求，并留下额外成长空间。真实情况还要逐项核对材料用途、时间与参加资格。';[['income',gross],['loss',v.loss],['gate',v.gate]].forEach(([name,num])=>{document.getElementById(name+'Bar').style.width=(num/400*100)+'%';document.getElementById(name+'Number').textContent=num});}
ids.forEach(id=>document.getElementById(id).addEventListener('input',calc));document.getElementById('resetSim').addEventListener('click',()=>{[100,60,40,80].forEach((v,i)=>document.getElementById(ids[i]).value=v);calc()});calc();
const search=document.getElementById('search'), sections=[...document.querySelectorAll('main>section')];
function filter(){const q=search.value.trim().toLowerCase();let count=0;sections.forEach(s=>{const show=!q||s.textContent.toLowerCase().includes(q);s.classList.toggle('hidden',!show);if(show)count++});document.getElementById('searchStatus').textContent=q?'匹配 '+count+' 个部分；清空搜索显示全部':'正文按经济、社交、渐进、商业化展开 · 图解与来源可离线阅读';}
search.addEventListener('input',filter);filter();document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',()=>{if(search.value){search.value='';filter()}}));
document.getElementById('print').addEventListener('click',()=>{search.value='';filter();document.querySelectorAll('details').forEach(d=>d.open=true);window.print()});
const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting)document.querySelectorAll('.sidebar a').forEach(a=>a.classList.toggle('active',a.hash==='#'+e.target.id))}),{rootMargin:'-12% 0px -65% 0px'});sections.forEach(s=>observer.observe(s));
'''

chapters=[
('overview','阅读导图','先看四个问题怎样连起来','四条主轴分工明确；地图、收入与战斗节奏分别放回解释它们的地方。',overview,False),
('economy','01 / 核心主轴','经济：玩家怎样获得资源，又怎样持续成长','先看资源去了哪里，再判断普通玩家能不能继续留在队伍里。',economy,True),
('social','02 / 核心主轴','社交：让不同的人有理由合作，也有理由竞争','联盟内互相帮助，联盟间争夺目标；地图与分工把这些关系变成具体行动。',social,True),
('progression','03 / 核心主轴','渐进：从眼前的小改善，走到长期的共同目标','买量、前期、副玩法承接与战斗周期，是同一条责任逐步增加的过程。',progression,True),
('monetization','04 / 核心主轴','商业化：钱买到了什么，成长又在哪里发挥作用','付费动机来自具体目标；长期收入依赖成员、对手和活动仍然值得参与。',monetization,True),
('ecology','综合判断','把四条线合起来，才看得见整体生态','既看高投入者能否发挥，也看普通成员和失败者能否继续回来。',ecology,False),
('method','研究说明','依据、未确认的部分与下一轮验证','保留分析规范的要求，用具体场景表达，不把框架词汇当作结论。',method,False),
('sources','参考资料','来源与版本边界','规则优先引用官方；社区资料用于补充结构和识别问题，不当作全体玩家统计。',source_html,False)]

hero_image=image('official-feature-1.png','WOS 官网熔炉升级宣传插画 · 非实机画面。<a href="https://whiteoutsurvival.centurygames.com/" target="_blank" rel="noopener noreferrer">查看来源</a>')
html='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="以经济、社交、渐进、商业化四条主轴，结合具体游戏行为与机制图解重新分析 WOS。"><title>WOS｜经济 · 社交 · 渐进 · 商业化</title><style>'+CSS+'</style></head><body id="top">'+SYMBOLS
html+='<header><div class="hero"><div><div class="eyebrow">参考游戏拆解 / WHITEOUT SURVIVAL</div><h1>经济、社交、渐进、商业化</h1><div class="tagline">四条线，解释 WOS 怎样持续运转</div><p>从“玩家每天做了什么”出发，解释资源、人、目标与付费如何相互作用。规则放回场景，结论配上图解。</p><div class="meta"><span>2026.10.15 公开资料</span><span>国际版为主</span><span>四主轴重构版</span></div></div><div class="hero-visual">'+hero_image+'</div></div></header>'
html+='<div class="layout"><nav class="sidebar" aria-label="报告目录"><div class="nav-label">四条核心主轴</div><a href="#overview">阅读导图</a><a class="core" href="#economy">01 经济<small>资源、消耗与普通玩家收入</small></a><a class="core" href="#social">02 社交<small>互助、分工、地图与对抗</small></a><a class="core" href="#progression">03 渐进<small>买量承接、前期与战斗节奏</small></a><a class="core" href="#monetization">04 商业化<small>购买动机与大额付费作用</small></a><div class="nav-secondary"><a href="#ecology">综合判断与可调规则</a><a href="#method">依据与待验证问题</a><a href="#sources">参考来源</a><a href="#top">↑ 返回顶部</a></div></nav><main><div class="toolbar"><input type="search" id="search" aria-label="搜索全文" placeholder="搜索：普通成员、集结、恢复…"><button id="print" type="button">打印／保存 PDF</button><div id="searchStatus" class="search-status" aria-live="polite"></div></div>'+''.join(section(*args) for args in chapters)+'</main></div><footer>WOS 参考拆解 · 经济 / 社交 / 渐进 / 商业化 · 事实、解释与待验证项分开</footer><script>'+JS+'</script></body></html>'
(ROOT/'index.html').write_text(html,encoding='utf-8',newline='\n')
print(json.dumps({'file':str(ROOT/'index.html'),'core_axes':4,'parts':len(chapters),'diagrams':html.count('class="diagram '),'official_images':3,'sources':len(SOURCES),'han_characters':len(re.findall('[\u4e00-\u9fff]',html)),'bytes':len(html.encode('utf-8'))},ensure_ascii=False))


