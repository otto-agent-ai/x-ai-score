# 圣诞祝福卡：X3 中文，EX3 英文
import io,contextlib
_src=open('xmas2.py').read()
with contextlib.redirect_stdout(io.StringIO()): exec(_src[:_src.rindex("for CUR,pre in [('zh',''),('en','E')]:")])
COPY='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2.500"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>'
CSS += '''
/* ---------- 圣诞祝福卡 ---------- */
.gh{display:flex;align-items:center;gap:8px;font:500 15px var(--ui);color:var(--ink)}
.gh .gl{margin-left:auto;font:500 12px var(--ui);padding:3px 9px;border-radius:999px;background:color-mix(in srgb,#1f7a5c 14%,transparent);color:#1f7a5c}
.gp{font:13px/19px var(--ui);color:var(--sub);margin:6px 0 12px}
.gq{position:relative;background:var(--field);border-radius:16px;padding:14px 16px;font:15px/22px -apple-system,"PingFang SC",system-ui,sans-serif;color:var(--ink);white-space:pre-line}
.gai{display:flex;align-items:center;gap:6px;margin-top:10px;font:12px/16px var(--ui);color:#8a5a00;background:#fff4d6;border-radius:10px;padding:7px 10px}
.gai b{font-weight:600}
.gbt{display:flex;gap:8px;margin-top:12px}
.gbt button{all:unset;display:inline-flex;align-items:center;gap:6px;padding:9px 14px;border-radius:999px;background:var(--panel);box-shadow:var(--bsh);font:14px var(--ui);color:var(--ink);cursor:pointer;white-space:nowrap}
.gbt button.p{background:var(--pri);color:#fff;box-shadow:none}
.gcard{position:relative;zoom:.8;width:1200px;height:675px;border-radius:28px;overflow:hidden;display:grid;grid-template-columns:400px 1fr;font-family:var(--ui);box-shadow:0 30px 60px -20px rgba(16,24,40,.35)}
.gcard .l{position:relative;background:linear-gradient(165deg,#2a9470,#1f7a5c 55%,#14533f);color:#fff;padding:48px 40px;display:flex;flex-direction:column}
.gcard .l .qwho b{font-size:20px;color:#fff}.gcard .l .qwho small{color:rgba(255,255,255,.75);font-size:16px}
.gcard .l .qwho .qa{width:56px;height:56px;border:3px solid rgba(255,255,255,.6)}
.gcard .l .k{margin-top:auto;position:relative;z-index:2;font-size:18px;opacity:.9}
.gcard .l .t{position:relative;z-index:2;font:800 54px/1.1 var(--ui);letter-spacing:-.01em;margin:10px 0 64px}
.gcard .r{position:relative;background:#fff;color:#0f1012;padding:76px 56px 34px;display:flex;flex-direction:column}
.gcard .r .q{font:26px/39px -apple-system,"PingFang SC",system-ui,sans-serif;white-space:pre-line;position:relative;padding-left:44px}
.gcard .r .q:before{content:"“";position:absolute;left:-4px;top:8px;font:700 72px/1 Georgia,serif;color:#1f7a5c}
.gcard .r .ai{margin-top:auto;display:inline-flex;align-self:flex-start;align-items:center;gap:8px;font-size:17px;color:#8a5a00;background:#fff4d6;border-radius:12px;padding:9px 14px}
.gcard .r .ft{margin-top:18px;display:flex;align-items:center;gap:10px;font-size:15px;color:#536471}
.gcard .r .ft b{color:#0f1012;font-weight:600}
.gcard .xhill{width:400px}
.gcard .ytree{left:292px;width:96px}
'''
G_EN="Here's the thing about Christmas — it's not just a holiday, it's a mindset. 🎄\n\n3 gifts that will 10x your 2027:\n1/ Gratitude\n2/ Consistency\n3/ Showing up\n\nUnlock your best self. Merry Christmas, legends 🚀"
G_ME="圣诞快乐！今年最大的收获是学会了早睡（并没有）。\n祝大家明年少加班，多发呆 🎄"
G_ME_EN="merry christmas!! biggest win this year: learning to sleep early (i did not)\nless overtime, more staring at walls in 2027 🎄"
XL3={
'zh':dict(title='圣诞祝福卡 · 如果 TA 来写圣诞祝福',sub='成分报告里多一张节日限定卡：读完 TA 最近的帖子，用 TA 的口吻写一句圣诞祝福。可以复制，也可以生成分享图。',
  name='成分报告',h='如果 TA 来写圣诞祝福',hme='如果我来写圣诞祝福',lim='圣诞限定',
  p='用 TA 最近发帖的口吻写一句圣诞祝福，看看像不像。',pme='用你最近发帖的口吻写一句圣诞祝福，可以直接拿去发。',
  go='🎁 写一条',wait='正在模仿 TA 的口吻…',ai=('AI 模仿','不是 TA 本人写的'),aime=('AI 模仿','按你最近的帖子写的'),
  copy='复制',share='生成分享图',again='换一条',post='拿去发帖',
  c=[('入口','成分报告出结果后，点评下面多一张卡。不点不生成，不多花钱。'),('生成中','用已经读到的那几条帖子，不用再翻页，几秒出结果。'),('看别人的主页','祝福下面固定带一条「AI 模仿，不是 TA 本人写的」，去不掉。'),('看自己的主页','标题换成「如果我来写」，多一个「拿去发帖」，把祝福填进发帖框。')],
  sk='我让 AI 模仿了 @growthdaily',st='如果 TA 来写\n圣诞祝福',sai='AI 模仿 @growthdaily 的口吻生成，不是本人写的',
  shT='分享图',shD='祝福放在最显眼的位置，下面一条去不掉的「AI 模仿」说明，避免被当成本人原话截图传播。用热闹版的彩灯、圣诞树和礼物。',
  brand='AI 浓度检测',tail='圣诞限定',
  notes=[('三处都标 AI 模仿','卡片里、分享图上、复制出来的文字末尾都带，复制的文字会加一句「（AI 模仿 @某某 的口吻）」。'),('需要大模型','本地规则写不出祝福。没配 Key 时这张卡显示「配置大模型后可用」。'),('跟着 TA 的语言','TA 平时用英文发帖就写英文，用中文就写中文，长度控制在一条帖子以内。'),('只在节日期间出现','跟「节日装饰」同一个开关，12 月 1 日到 1 月 1 日。')]),
'en':dict(title='Holiday greeting card · If they wrote a Christmas greeting',sub='A holiday-only card inside the ingredient report. After reading their recent posts, it writes a Christmas greeting in their voice. Copy it or turn it into a share image.',
  name='Ingredient report',h='If they wrote a Christmas greeting',hme='If I wrote a Christmas greeting',lim='Holiday edition',
  p='A Christmas greeting in the voice of their recent posts. See how close it gets.',pme='A Christmas greeting in the voice of your recent posts. Post it if you like it.',
  go='🎁 Write one',wait='Getting their voice right…',ai=('AI imitation','Not written by them'),aime=('AI imitation','Based on your recent posts'),
  copy='Copy',share='Make share image',again='Another one',post='Use in a post',
  c=[('Entry','After the report is done, a new card sits under the verdict. Nothing is generated until you tap.'),('Writing','Uses the posts already read. No more scrolling, takes a few seconds.'),('On someone else\'s profile','An "AI imitation, not written by them" line is always attached and can\'t be removed.'),('On your own profile','The title becomes "If I wrote" and "Use in a post" drops the greeting into the composer.')],
  sk='I asked AI to imitate @growthdaily',st='If they wrote\na Christmas\ngreeting',sai='AI imitation of @growthdaily\'s voice. Not written by them.',
  shT='Share image',shD='The greeting takes center stage, with an "AI imitation" line that can\'t be removed, so nobody mistakes it for a real quote. Uses the festive lights, tree and gifts.',
  brand='AI Score',tail='Holiday edition',
  notes=[('Labelled in three places','On the card, on the share image and at the end of copied text, which gets "(AI imitation of @handle\'s voice)".'),('Needs a model','Local rules can\'t write. Without a key the card says "Available once a model is set up".'),('Follows their language','English posters get English, Chinese posters get Chinese, kept within one post.'),('Holiday period only','Same switch as holiday decorations, Dec 1 to Jan 1.')]),
}
for CUR,pre in [('zh',''),('en','E')]:
    X_=XL3[CUR]
    def cap(i): n,(t,d)=i+1,X_['c'][i]; return f'<div class="cap" style="min-height: 84px"><b><i>{n}</i>{t}</b>{d}</div>'
    hd=lambda t: f'<div class="gh">🎄 {t}<span class="gl">{X_["lim"]}</span></div>'
    def wrap(inner,me=False):
        t4=L('titles')[4]
        top=f'<div class="pn" style="padding: 12px 16px"><div class="qwho"><span class="qa"></span><div><b>{"Suzie" if me else "Growth Mindset"}</b><small>{"@you" if me else "@growthdaily"}</small></div><span class="qtg" style="margin-left: auto">{L("titles")[1][1] if me else t4[1]} · {22 if me else 86}</span></div></div>'
        return f'<div class="fx rel" style="width: 400px">{SNOW(360,30,13)}<div class="fh">{LOGO(36)}<b>{X_["name"]}</b><span class="sp"></span><button class="cb">{X}</button></div>{top}<div class="pn" style="position: relative">{inner}</div></div>'
    ai=lambda a: f'<div class="gai">🤖 <b>{a[0]}</b>· {a[1]}</div>'
    k1=wrap(hd(X_['h'])+f'<p class="gp">{X_["p"]}</p><button class="prim" style="width: 100%; box-sizing: border-box">{X_["go"]}</button>')
    k2=wrap(hd(X_['h'])+f'<div class="msg n" style="margin: 12px 0 0">{X_["wait"]}</div><div class="sk" style="margin-top: 14px"></div><div class="sk" style="width: 86%"></div><div class="sk" style="width: 60%"></div>')
    k3=wrap(hd(X_['h'])+f'<div class="gq" style="margin-top: 12px">{G_EN}</div>{ai(X_["ai"])}<div class="gbt"><button class="p">{X_["share"]}</button><button>{COPY}{X_["copy"]}</button><button>{X_["again"]}</button></div>')
    k4=wrap(hd(X_['hme'])+f'<p class="gp">{X_["pme"]}</p><div class="gq">{G_ME if CUR=="zh" else G_ME_EN}</div>{ai(X_["aime"])}<div class="gbt"><button class="p">{X_["post"]}</button><button>{COPY}{X_["copy"]}</button><button>{X_["again"]}</button></div>',me=True)
    cols=''.join(f'<div class="xcol" style="width: 290px">{cap(i)}{k}</div>' for i,k in enumerate([k1,k2,k3,k4]))
    flakes=''.join(f'<span class="xflake" style="left: {x}px; top: {y}px; width: {s}px; height: {s}px; opacity: {o}">{FLAKE}</span>' for x,y,s,o in [(300,170,30,.8),(60,200,22,.7),(200,250,14,.6),(330,300,18,.6),(120,330,26,.6),(250,60,16,.6),(160,150,12,.5)])
    hill='<svg class="xhill" viewBox="0 0 470 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40C80 10 150 14 235 34s160 14 235-14V70H0z" fill="rgba(255,255,255,.28)"/><path d="M0 56C90 30 170 40 250 52s150 6 220-10V70H0z" fill="#fff"/></svg>'
    share=f'''<div class="gcard"><div class="l">{flakes}<span class="ytree">{TREE}</span>{hill}{HAT.replace('class="xhat"','class="xhat2" style="position: absolute; left: 24px; top: 22px; width: 50px; transform: rotate(-16deg); z-index: 3"')}<div class="qwho"><span class="qa"></span><div><b>Growth Mindset</b><small>@growthdaily</small></div></div>
<div class="k">{X_["sk"]}</div><div class="t" style="white-space: pre-line{"; font-size: 44px" if CUR=="en" else ""}">{X_["st"]}</div></div>
<div class="r">{LIGHTS(800).replace('class="xlights"','class="xlights" style="position: absolute; left: 0; top: 8px"')}<div class="q">{G_EN}</div><div class="ai">🤖 {X_["sai"]}</div>
<div class="ft">{LOGO(28)}<b>{X_["brand"]}</b><span>· {X_["tail"]}</span></div><span class="ygifts" style="bottom: 22px">{GIFT("#e0304a","#f2be1a")}{GIFT("#1f7a5c","#f2be1a")}{GIFT("#3b8bf6","#f2be1a")}</span></div></div>'''
    left=f'<div class="xcol" style="width: 250px"><div class="cap"><b><i>5</i>{X_["shT"]}</b>{X_["shD"]}</div></div>'
    notes=''.join(f'<div><b>{a}</b>{b}</div>' for a,b in X_['notes'])
    H=1420
    board(pre+'X3.dc.html',X_['title'],f'<div class="fl"><h1>{X_["title"].split(" · ")[0]}<span>{X_["sub"]}</span></h1><div class="xrow" style="gap: 40px">{cols}</div><div class="xrow" style="margin-top: 44px">{left}{share}</div><div class="xnotes">{notes}</div></div>')
    for q in (f'{S}/{pre}X3.dc.html', f'prev-{pre}X3.html'):
        x=open(q).read().replace('height: 900px',f'height: {H}px').replace('"height":900',f'"height":{H}')
        if CUR=='en': x=x.replace('lang="zh-CN"','lang="en"')
        open(q,'w').write(x)
print('ok')
