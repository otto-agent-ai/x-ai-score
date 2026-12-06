# 用户画像「成分报告」画板：P1 主页+报告卡，P2 称号与标签，P3 状态，P4 分享图；EP* 为英文版
exec(open('tags25.py').read())
src = open('states4.py').read()
exec(src[:src.index("exec(open('bridge.py')")])
exec(open('bridge.py').read())
exec(open('flows.py').read())

CSS += '''
/* ---------- 个人主页 ---------- */
.qprof{position:absolute;left:400px;top:0;width:600px;min-height:900px;border-left:1px solid var(--line);border-right:1px solid var(--line);font-family:-apple-system,"PingFang SC","Segoe UI",system-ui,sans-serif;color:var(--ink);background:var(--bg)}
.qph{display:flex;align-items:center;gap:28px;padding:6px 16px;height:53px}
.qph b{font-size:20px;display:block}.qph span{font-size:13px;color:var(--sub)}
.qbn{height:200px;background:linear-gradient(120deg,#ffd2a8,#ff8fb1 45%,#a78bfa)}
.qpav{width:134px;height:134px;border-radius:50%;border:4px solid var(--bg);background:linear-gradient(135deg,#f6a,#fa6);margin:-70px 0 0 16px}
.qpact{display:flex;justify-content:flex-end;gap:8px;margin:-56px 16px 0 0;height:56px;align-items:flex-start}
.qpact span{height:34px;padding:0 16px;border-radius:999px;display:grid;place-items:center;font-weight:700;font-size:15px;border:1px solid var(--edge)}
.qpact span.qk{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.qpin{padding:14px 16px 0}
.qpin .qnm{font-size:20px;font-weight:800}.qpin .qhd{font-size:15px;color:var(--sub);margin-top:2px}
.qpin .qbio{font-size:15px;line-height:20px;margin-top:12px}
.qpin .qst{font-size:15px;color:var(--sub);margin-top:12px}.qpin .qst b{color:var(--ink);margin-right:4px}
.qptabs{display:flex;border-bottom:1px solid var(--line);margin-top:14px}
.qptabs span{flex:1;text-align:center;padding:16px 0;font-size:15px;color:var(--sub)}
.qptabs span.on{color:var(--ink);font-weight:700;box-shadow:0 -4px 0 var(--blue) inset}
.qprof .tw{border-bottom:1px solid var(--line)}
/* 主页上的入口 */
.qpchip{all:unset;box-sizing:border-box;display:inline-flex;align-items:center;gap:8px;height:30px;padding:0 13px 0 11px;margin-top:12px;border-radius:999px;background:var(--soft);font:400 14px/1 var(--ui);color:var(--sub);cursor:pointer}
.qmix{width:10px;height:10px;border-radius:50%;flex:none;background:conic-gradient(var(--s0),var(--s1),var(--s2),var(--s3),var(--s4),var(--s0))}
.qpchip b{font-weight:600;color:var(--ink)}
.qpchip .n{font:600 18px/1 "Barlow Condensed",system-ui,sans-serif;color:var(--ink)}
.qpchip.on{box-shadow:0 0 0 2px var(--blue) inset;background:var(--card)}
.qpchip.wait .sd{animation:none;opacity:.5}
/* 报告卡 */
.qrp{position:absolute}
.qwho{display:flex;align-items:center;gap:10px}
.qwho .qa{width:36px;height:36px;border-radius:50%;background:linear-gradient(135deg,#f6a,#fa6);flex:none}
.qwho b{display:block;font-size:15px;font-weight:600}.qwho small{font-size:13px;color:var(--sub)}
.qwho .qtg{margin-left:auto;font-size:12px;padding:3px 9px;border-radius:999px;background:var(--field);color:var(--sub);white-space:nowrap}
.qvrd{display:flex;align-items:flex-end;gap:14px;margin-top:16px}
.qvrd .qttl{font:700 34px/1 var(--ui);letter-spacing:-.01em}
.qvrd .qttl small{display:block;font-size:13px;font-weight:400;color:var(--sub);margin-bottom:8px;letter-spacing:0}
.qvrd .qsub{font-size:14px;color:var(--sub);margin-top:6px}
.qvrd .big{margin-left:auto;text-align:right}
.qvrd .big small{display:block;font:400 12px/1 var(--ui);color:var(--sub);margin-top:6px}
.qt4{color:#c01848}.qt3{color:#a8520a}.qt2{color:#8a6a00}.qt1{color:#4e7a16}.qt0{color:#0b7268}
.page.dim .qt4{color:#ff6b97}.page.dim .qt0{color:#3cc9b9}
.qtags{display:flex;flex-wrap:wrap;gap:6px}
.qtg2{display:inline-flex;align-items:center;gap:7px;padding:4px 12px 4px 4px;border-radius:999px;background:color-mix(in srgb,var(--tc) 11%,var(--panel));color:color-mix(in srgb,var(--tc) 62%,var(--ink));font-size:14px;font-weight:500;white-space:nowrap}
.qtg2 u{text-decoration:none;width:24px;height:24px;border-radius:50%;background:var(--panel);display:grid;place-items:center;font-size:14px;box-shadow:0 1px 2px rgba(16,24,40,.08)}
.qroast{position:relative;font-size:15px;line-height:23px;padding-left:26px}
.qroast:before{content:"“";position:absolute;left:0;top:-6px;font:700 40px/1 Georgia,serif;color:var(--pri)}
.qlh{display:flex;align-items:baseline;justify-content:space-between;gap:10px}
.qlh b{font:600 16px/1 var(--ui)}.qlh span{font-size:12px;color:var(--sub)}
.qstack{display:flex;gap:3px;height:16px;margin-top:14px}
.qstack i{border-radius:5px;min-width:6px}.qstack i:first-child{border-radius:8px 5px 5px 8px}.qstack i:last-child{border-radius:5px 8px 8px 5px}
.qleg{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px;margin-top:14px}
.qleg div{display:flex;align-items:center;gap:8px;font-size:14px;min-width:0}
.qleg div i{width:10px;height:10px;border-radius:3px;flex:none}
.qleg div span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.qleg div b{margin-left:auto;font:600 20px/1 "Barlow Condensed",system-ui,sans-serif}
.qleg div b small{font-size:13px;font-weight:500;color:var(--sub);margin-left:1px}
.qbtns{display:flex;gap:8px}.qbtns .prim{flex:1}
.qbtns .ghost{all:unset;padding:0 18px;border-radius:999px;background:var(--panel);box-shadow:var(--bsh);display:grid;place-items:center;font-size:15px}
/* 称号一览 */
.qttlg{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:30px}
.qtc{background:var(--panel);border-radius:20px;padding:16px;box-shadow:var(--bsh);font-family:var(--ui)}
.qtc .qrg{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--sub)}
.qtc .qrg .sd{width:10px;height:10px}
.qtc b{display:block;font-size:26px;font-weight:700;margin:12px 0 6px;letter-spacing:-.01em}
.qtc p{margin:0;font-size:14px;line-height:20px;color:var(--sub)}
.qtc q{display:block;margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-size:14px;line-height:20px;quotes:"“" "”"}
.qtgg{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin-top:10px}
.qgh{font:500 13px/1 var(--ui);color:var(--sub);margin-top:22px}
.qen{display:block;font:500 12px/1 var(--ui);color:var(--sub);margin:-2px 0 8px 2px}
.qtgc{background:var(--panel);border-radius:16px;padding:12px 14px;box-shadow:var(--bsh);font-family:var(--ui)}
.qtgc .qtg2{margin-bottom:8px}.qtgc{padding:10px 12px 11px}
.qtgc p{margin:0;font-size:13px;line-height:18px;color:var(--sub)}
.qsec{font:600 18px/1 var(--ui);margin-top:30px}
.qsec span{font-size:14px;font-weight:400;color:var(--sub);margin-left:10px}
/* 分享图 */
.qshare{position:absolute;left:120px;top:150px;width:1200px;height:675px;border-radius:28px;overflow:hidden;display:grid;grid-template-columns:470px 1fr;font-family:var(--ui);box-shadow:0 30px 60px -20px rgba(16,24,40,.35)}
.qshare .qlf{background:linear-gradient(160deg,#ff5c8a,#e0245e 55%,#a3123f);color:#fff;padding:48px 44px;display:flex;flex-direction:column}
.qshare .qlf .qwho b{font-size:20px}.qshare .qlf .qwho small{color:rgba(255,255,255,.75);font-size:16px}
.qshare .qlf .qwho .qa{width:56px;height:56px;border:3px solid rgba(255,255,255,.6)}
.qshare .qlf .qk{margin-top:auto;font-size:18px;opacity:.85}
.qshare .qlf .qtt{font:800 104px/1 var(--ui);letter-spacing:-.02em;margin-top:10px}
.qshare .qlf .qsc{display:flex;align-items:baseline;gap:12px;margin-top:22px}
.qshare .qlf .qsc b{font:600 88px/.8 "Barlow Condensed",system-ui,sans-serif}
.qshare .qlf .qsc span{font-size:18px;opacity:.85}
.qshare .qrt{background:#fff;padding:44px 44px 30px;display:flex;flex-direction:column;gap:22px;color:#0f1012}
.qshare .qrt{--panel:#fff;--ink:#0f1012;--sub:#536471}
.qshare .qrt .qtg2{font-size:18px;padding:6px 16px 6px 6px;gap:9px}.qshare .qrt .qtg2 u{width:32px;height:32px;font-size:18px}
.qshare .qrt .qroast{font-size:21px;line-height:31px;padding-left:34px}
.qshare .qrt .qroast:before{font-size:54px}
.qshare .qlblbox{background:#f6f7f9;border-radius:22px;padding:22px 24px}
.qshare .qlh b{font-size:22px}.qshare .qlh span{font-size:15px}
.qshare .qstack{height:24px;gap:4px;margin-top:18px}.qshare .qstack i{border-radius:7px}.qshare .qstack i:first-child{border-radius:12px 7px 7px 12px}.qshare .qstack i:last-child{border-radius:7px 12px 12px 7px}
.qshare .qleg{gap:14px 36px;margin-top:20px}.qshare .qleg div{font-size:18px}.qshare .qleg div i{width:13px;height:13px;border-radius:4px}.qshare .qleg div b{font-size:28px}.qshare .qleg div b small{font-size:17px}
.qshare .qft{margin-top:auto;display:flex;align-items:center;gap:10px;font-size:15px;color:#536471}
.qshare .qft b{color:#0f1012;font-weight:600}
'''

LANGS = {
'zh': dict(
  hl='zh-CN', name='成分报告', near='根据最近 5 条帖子', avg='AI 浓度均值', tagsL='特征', roastL='点评', label='配料表',
  ingr=[('AI 代笔',62,'var(--s4)'),('营销话术',21,'var(--s3)'),('本人亲笔',12,'var(--s0)'),('表情包',5,'var(--s2)')],
  lblnote='按最近 5 条帖子估算', share='生成分享图', again='重新测', by='由 Claude Opus 5.5 判断 · 仅供娱乐',
  roast='每条推都像产品发布会，连早安都要配火箭。五条里有三条以「Here\'s the thing」开头，建议偶尔说句人话，大家想认识你本人。',
  tags=[TAGS[i][3] for i in (0,1,3)],
  titles=[('0–20','纯血活人','错别字、口癖、情绪都是真的。','打字像说话，三句里两句是「哈哈哈」，AI 学不来。'),
          ('20–40','偶尔借个脑','大部分自己写，偶尔让 AI 润个色。','正文是本人，结尾那句金句可能借来的。'),
          ('40–60','人机合体','一半自己一半 AI，赛博半人马。','上一条在吐槽外卖，下一条在讲「三个底层认知」。'),
          ('60–80','AI 代言人','多数是 AI 写的，偶尔露出真人。','发帖很勤，回复区却很少出现本人。'),
          ('80–100','伪人','几乎没有人类痕迹。','每条推都像产品发布会。')],
  tagl=[(t[3],t[4]) for t in TAGS],
  p1=('成分报告 · 在个人主页测一个人','在别人主页的简介下面多一个小入口。点一下读 TA 最近 5 条帖子，弹出成分报告。只评内容和发帖风格，调侃但不骂人。'),
  p2=('称号与标签','主称号按 AI 浓度均值分 5 档，颜色和帖子标签一致；特征标签按发帖习惯判断，最多显示 3 个。','5 个主称号','25 个特征标签','每人最多显示 3 个。灰色小字是英文版的名字，重新起的，不是直译'),
  p3=('入口和报告卡的其他状态','入口跟着测量状态变化；样本不够时不硬测。'),
  st=[('入口：还没测','简介下面的小胶囊，跟帖子标签同一套样式。'),('测量中','卡片先出骨架。胶囊上的圆点闪烁。'),('样本太少','能读到的原创帖子不到 5 条时，不给结论。'),('测完后的入口','胶囊直接显示称号和分数，点一下重新打开报告。')],
  entry='测测 TA 的成分', reading='正在读 TA 最近 5 条帖子…', fewT='帖子太少，测不准', fewP='TA 能读到的原创帖子不到 5 条（转帖不算）。往下滚一点让页面多加载几条，再试一次。', retry='再试一次',
  p4=('分享图','1200 × 675，正好是 X 帖子里图片的比例。左边是称号和分数，右边是标签、点评和配料表。'),
  shareWho='我测了 @growthdaily 的成分', shareTail='测测你关注的人', brand='AI 浓度检测',
  ph=('Growth Mindset','812 帖子'), bio='Helping you 10x your mindset 🚀 | AI · Productivity · Growth | DM for collabs', stat=('1,204','正在关注','38.6K','关注者'), tabs=['帖子','回复','亮点','媒体'], follow='关注',
),
'en': dict(
  hl='en', name='Ingredient report', near='Based on last 5 posts', avg='Avg AI score', tagsL='Traits', roastL='Verdict', label='Ingredients',
  ingr=[('AI ghostwriting',62,'var(--s4)'),('Marketing speak',21,'var(--s3)'),('Actually them',12,'var(--s0)'),('Emoji',5,'var(--s2)')],
  lblnote='Estimated from last 5 posts', share='Make share image', again='Re-test', by='Judged by Claude Opus 5.5 · just for fun',
  roast='Every post reads like a product launch, even the good mornings come with a rocket. Three of five open with "Here\'s the thing." Say something human now and then, people want to meet you.',
  tags=[TAGS[i][5] for i in (0,1,3)],
  titles=[('0–20','Certified Human','Typos, tics and real feelings.','Types like they talk. Two out of three replies are "lmao". No AI writes like that.'),
          ('20–40','Mostly Human','Writes their own, lets AI polish now and then.','The post is theirs. That last punchy line might be borrowed.'),
          ('40–60','Cyborg','Half them, half AI.','One post rants about takeout, the next lists "3 mental models".'),
          ('60–80','Ghostwritten','Mostly AI, with the odd human moment.','Posts a lot, but rarely shows up in their own replies.'),
          ('80–100','Replicant','Barely a trace of a human.','Every post reads like a product launch.')],
  tagl=[(t[5],t[6]) for t in TAGS],
  p1=('Ingredient report · test someone from their profile','A small button under the bio. One click reads their last 5 posts and opens the report. It roasts the writing, never the person.'),
  p2=('Titles and traits','The main title comes from the average AI score in 5 bands, same colors as the post tags. Traits come from posting habits; up to 3 are shown.','5 titles','25 traits','Up to 3 per person'),
  p3=('Other states of the entry and report','The entry follows the test state. With too few posts, it doesn\'t guess.'),
  st=[('Entry: not tested','A small pill under the bio, same style as post tags.'),('Testing','The card shows a skeleton first. The pill\'s dot pulses.'),('Too few posts','With fewer than 5 original posts, no verdict.'),('Entry after testing','The pill shows the title and score. Click to reopen the report.')],
  entry='Test their ingredients', reading='Reading their last 5 posts…', fewT='Too few posts to tell', fewP='Fewer than 5 original posts are loaded (reposts don\'t count). Scroll a bit to load more, then try again.', retry='Try again',
  p4=('Share image','1200 × 675, the size of an image in an X post. Title and score on the left; traits, verdict and ingredients on the right.'),
  shareWho='I tested @growthdaily', shareTail='Test the people you follow', brand='AI Score',
  ph=('Growth Mindset','812 posts'), bio='Helping you 10x your mindset 🚀 | AI · Productivity · Growth | DM for collabs', stat=('1,204','Following','38.6K','Followers'), tabs=['Posts','Replies','Highlights','Media'], follow='Follow',
)}

SHARE_I='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"></path></svg>'
BACK='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"></path></svg>'

def L(k): return LANGS[CUR][k]

TMETA=[(t[1],t[2]) for t in TAGS]
def tagchip(i):
    e,c=TMETA[i]
    return f'<span class="qtg2" style="--tc: {c}"><u>{e}</u>{L("tagl")[i][0]}</span>'
def lbl(scale=None):
    bar=''.join(f'<i style="flex: {v}; background: {c}"></i>' for n,v,c in L('ingr'))
    leg=''.join(f'<div><i style="background: {c}"></i><span>{n}</span><b>{v}<small>%</small></b></div>' for n,v,c in L('ingr'))
    return f'<div class="qlh"><b>{L("label")}</b><span>{L("lblnote")}</span></div><div class="qstack">{bar}</div><div class="qleg">{leg}</div>'

def chip(state='idle'):
    if state=='idle': return f'<button class="qpchip"><span class="qmix"></span>{L("entry")}</button>'
    if state=='wait': return f'<button class="qpchip wait"><span class="sd c2"></span>{L("reading")}</button>'
    if state=='few': return f'<button class="qpchip"><span class="sd"></span>{L("fewT")}</button>'
    return f'<button class="qpchip{" on" if state=="on" else ""}"><span class="sd c4"></span><b>{L("titles")[4][1]}</b><span class="n">86</span></button>'

def report():
    t=L('titles')[4]
    tags=''.join(tagchip(i) for i in [0,1,3])
    return f'''<div class="fx rel" style="width: 400px">
<div class="fh">{LOGO(36)}<b>{L("name")}</b><span class="sp"></span><button class="cb" aria-label="share">{SHARE_I}</button><button class="cb" aria-label="close">{X}</button></div>
<div class="pn"><div class="qwho"><span class="qa"></span><div><b>Growth Mindset</b><small>@growthdaily</small></div><span class="qtg">{L("near")}</span></div>
<div class="qvrd"><div><div class="qttl qt4">{t[1]}</div><div class="qsub">{t[2]}</div></div><div class="big">86<small>{L("avg")}</small></div></div>
<div class="trk"><span class="knob" style="left: 86%"></span></div></div>
<div class="pn"><div class="lb2"><span>{L("tagsL")}</span></div><div class="qtags">{tags}</div>
<div class="lb2" style="margin-top: 18px"><span>{L("roastL")}</span></div><p class="qroast" style="margin: 0">{L("roast")}</p></div>
<div class="pn">{lbl()}</div>
<div class="qbtns"><button class="prim">{L("share")}</button><button class="ghost">{L("again")}</button></div>
<div class="ff"><span>{L("by")}</span></div>
</div>'''

def profile(state='on'):
    tabs=''.join(f'<span{" class=\"on\"" if i==0 else ""}>{t}</span>' for i,t in enumerate(L('tabs')))
    post=tpl.split('SLOT_POST')[0]
    post=post.replace('Here\'s the thing about AI','<span class="hb l4">Here\'s the thing about AI</span>',1)
    a,b,c,d=L('stat')
    return f'''<div class="qprof"><div class="qph">{BACK}<div><b>{L("ph")[0]}</b><span>{L("ph")[1]}</span></div></div>
<div class="qbn"></div><div class="qpav"></div><div class="qpact"><span>···</span><span class="qk">{L("follow")}</span></div>
<div class="qpin"><div class="qnm">Growth Mindset</div><div class="qhd">@growthdaily</div><div class="qbio">{L("bio")}</div>
<div class="qst"><b>{a}</b>{b}&nbsp;&nbsp;&nbsp;<b>{c}</b>{d}</div>{chip(state)}</div>
<div class="qptabs">{tabs}</div>{post}<div>{globals()['chip_post'](88)}</div></div></div></div>'''

def chip_post(n):
    lv=min(4,n//20)
    word='AI 浓度' if CUR=='zh' else 'AI score'
    return f'<button class="chip"><span class="sd c{lv}"></span>{word} <b>{n}</b></button>'

def heading(h,s): return f'<h1>{h}<span>{s}</span></h1>'

for CUR,pre in [('zh',''),('en','E')]:
    lang=L('hl')
    # P1
    inner=profile('on')+f'<span class="link" style="left: 532px; top: 464px; width: 498px"></span><div class="qrp" style="left: 1030px; top: 40px">{report()}</div>'+dock(active=True)
    board(pre+'P1.dc.html',L('p1')[0],inner)
    # P2
    t=''.join(f'<div class="qtc"><div class="qrg"><span class="sd c{i}"></span>{r}</div><b class="qt{i}">{n}</b><p>{d}</p><q>{ex}</q></div>' for i,(r,n,d,ex) in enumerate(L('titles')))
    g=''
    for gi,gn in enumerate(G_ZH if CUR=='zh' else G_EN):
        cards=''.join(f'<div class="qtgc">{tagchip(i)}{("<span class=\"qen\">EN · "+TAGS[i][5]+"</span>") if CUR=="zh" else ""}<p>{L("tagl")[i][1]}</p></div>' for i in range(len(TAGS)) if TAGS[i][7]==gi)
        g+=f'<div class="qgh">{gn}</div><div class="qtgg">{cards}</div>'
    h,s,a,b,c=L('p2')
    board(pre+'P2.dc.html',h,f'<div class="fl">{heading(h,s)}<div class="qsec">{a}</div><div class="qttlg">{t}</div><div class="qsec">{b}<span>{c}</span></div>{g}</div>')
    for q in (f'{S}/{pre}P2.dc.html', f'prev-{pre}P2.html'):
        x=open(q).read().replace('height: 900px','height: 1440px').replace('"height":900','"height":1440'); open(q,'w').write(x)
    # P3
    st=L('st')
    def col(n,tt,d,inner): return f'<div class="flc" style="width: 290px"><div class="cap"><b><i>{n}</i>{tt}</b>{d}</div>{inner}</div>'
    def mini(c): return f'<div style="background: var(--bg); border: 1px solid var(--line); border-radius: 16px; padding: 4px 16px 16px">{c}</div>'
    skel=f'<div class="fx rel" style="width: 400px"><div class="fh">{LOGO(36)}<b>{L("name")}</b><span class="sp"></span><button class="cb">{X}</button></div><div class="pn"><div class="qwho"><span class="qa"></span><div><b>Growth Mindset</b><small>@growthdaily</small></div></div><div class="msg n" style="margin-top: 16px">{L("reading")}</div><div class="sk" style="height: 30px; width: 50%; margin-top: 14px"></div><div class="sk"></div><div class="sk" style="width: 70%"></div></div><div class="pn"><div class="sk"></div><div class="sk"></div><div class="sk" style="width: 60%"></div></div></div>'
    few=f'<div class="fx rel" style="width: 400px"><div class="fh">{LOGO(36)}<b>{L("name")}</b><span class="sp"></span><button class="cb">{X}</button></div><div class="pn"><div class="empty2"><div class="ic"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h9M4 17h5"></path></svg></div><b>{L("fewT")}</b><p>{L("fewP")}</p></div></div><button class="prim">{L("retry")}</button></div>'
    h,s=L('p3')
    board(pre+'P3.dc.html',h,f'<div class="fl">{heading(h,s)}<div class="fls">'+
      col(1,*st[0],mini(f'<div class="qbio" style="font-size: 15px; padding-top: 12px">{L("bio")}</div>'+chip('idle')))+
      col(2,*st[1],mini(chip('wait'))+'<div style="height: 6px"></div>'+skel)+
      col(3,*st[2],mini(chip('few'))+'<div style="height: 6px"></div>'+few)+
      col(4,*st[3],mini(chip('done')))+'</div></div>')
    # P4 share image
    t4=L('titles')[4]
    tags=''.join(tagchip(i) for i in [0,1,3])
    h,s=L('p4')
    share=f'''<div class="qshare"><div class="qlf"><div class="qwho"><span class="qa"></span><div><b>Growth Mindset</b><small>@growthdaily</small></div></div>
<div class="qk">{L("shareWho")}</div><div class="qtt" style="font-size: {104 if CUR=='zh' else 76}px">{t4[1]}</div><div class="qsc"><b>86</b><span>{L("avg")}</span></div></div>
<div class="qrt"><div class="qtags">{tags}</div><p class="qroast" style="margin: 0">{L("roast")}</p><div class="qlblbox">{lbl()}</div>
<div class="qft">{LOGO(28)}<b>{L("brand")}</b><span>· {L("shareTail")}</span><span style="margin-left: auto">{L("by")}</span></div></div></div>'''
    board(pre+'P4.dc.html',h,f'<div class="fl">{heading(h,s)}</div>{share}')
    if CUR=='en':
        import glob
        for f in ['EP1','EP2','EP3','EP4']:
            p=f'{S}/{f}.dc.html'; x=open(p).read().replace('lang="zh-CN"','lang="en"'); open(p,'w').write(x)
            q=f'prev-{f}.html'; x=open(q).read().replace('lang="zh-CN"','lang="en"'); open(q,'w').write(x)
print('ok')
