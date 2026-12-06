# 圣诞热闹版：X2 中文，EX2 英文（放在 X1 旁边对比）
import io,contextlib
_src=open('xmas.py').read()
with contextlib.redirect_stdout(io.StringIO()): exec(_src[:_src.index("for CUR,pre in [('zh',''),('en','E')]:")])

STAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.800l3 6.500 7 .900-5.200 4.800 1.400 7-6.200-3.500L5.800 21l1.400-7L2 9.200l7-.900z" fill="#f2be1a" stroke="#fff" stroke-width="1.600" stroke-linejoin="round"/></svg>'
TREE='<svg viewBox="0 0 60 80" aria-hidden="true"><rect x="26" y="66" width="8" height="12" rx="2" fill="#8a5a2b"/><path d="M30 4l14 20h-7l12 18h-8l13 22H6l13-22h-8l12-18h-7z" fill="#1f7a5c"/><path d="M30 4l14 20h-7l12 18h-8l13 22H30z" fill="#2a9470"/><circle cx="24" cy="30" r="3" fill="#e8b04a"/><circle cx="37" cy="40" r="3" fill="#e0304a"/><circle cx="22" cy="52" r="3" fill="#3b8bf6"/><circle cx="40" cy="57" r="3" fill="#e8b04a"/><circle cx="31" cy="20" r="2.500" fill="#e0304a"/><path d="M30 0l1.800 3.800 4.200.500-3.100 2.900.800 4.100L30 9.300l-3.700 2 .800-4.100L24 4.300l4.200-.500z" fill="#f2be1a"/></svg>'
def GIFT(c,r='#fff'): return f'<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="5" y="16" width="30" height="21" rx="3" fill="{c}"/><rect x="3" y="11" width="34" height="8" rx="2.500" fill="{c}"/><rect x="3" y="11" width="34" height="8" rx="2.500" fill="rgba(0,0,0,.12)"/><rect x="17.500" y="11" width="5" height="26" fill="{r}"/><path d="M20 11c-3-7-10-7-10-3s6 4 10 3zm0 0c3-7 10-7 10-3s-6 4-10 3z" fill="{r}"/></svg>'

CSS += '''
/* ---------- 圣诞热闹版 ---------- */
.yscene{position:relative;overflow:hidden}
.yfl{position:absolute;color:#b9c6d6;pointer-events:none}
.ycane{background:repeating-linear-gradient(135deg,#e0304a 0 7px,#fff 7px 14px)}
.ydock{position:relative;display:inline-block;padding:4px 4px 4px 4px;border-radius:36px 0 0 36px;margin-top:10px}
.ydock .dock2{box-shadow:none}
.ychip{position:relative;display:inline-block}
.ychip .xsnow{left:10px;top:9px;filter:drop-shadow(0 1px .5px rgba(16,24,40,.18))}
.ychip .yic{position:absolute;right:-15px;top:1px;font-size:15px;transform:rotate(12deg)}
.ystar{position:absolute;top:50%;width:30px;height:30px;margin:-16px 0 0 -15px;filter:drop-shadow(0 1px 2px rgba(0,0,0,.25))}
.ylt{position:relative;height:26px;margin:-4px 0 -8px;overflow:hidden}
.ylt .xlights{position:absolute;left:0;top:-2px}
.yprim{position:relative}
.ygifts{position:absolute;right:26px;bottom:14px;display:flex;align-items:flex-end;gap:2px;z-index:3}
.ygifts svg{width:44px}.ygifts svg:first-child{width:58px}
.ytree{position:absolute;left:300px;bottom:6px;width:150px;z-index:1;opacity:.96}
.yrib{position:absolute;left:0;right:0;bottom:0;height:16px;z-index:4}
.yframe{position:absolute;inset:0;border-radius:28px;pointer-events:none;z-index:5;box-shadow:0 0 0 6px #fff inset,0 0 0 10px #e0304a inset}
.ytl{position:relative;border:1px solid var(--line);border-radius:16px;background:var(--bg);padding:14px 16px;overflow:hidden}
'''
XL2={
'zh':dict(title='圣诞小元素（热闹版）· 和左边的克制版对比',sub='在克制版的基础上加料：彩灯、飘雪、星星、礼物、圣诞树。分数的颜色依然不动，红色只代表高分。',
  c=[('悬浮按钮','圣诞帽，顶上积雪，周围飘几片雪花。'),('帖子标签','小彩球加积雪，再按分数配一个图标：像人写的是雪人，说不准是礼物，像 AI 的是机器人。'),('批注卡片','积雪、冬青、标题下一串彩灯，分数滑块变成一颗星星。'),('成分报告','同样的积雪和彩灯，头像戴帽子，称号旁「圣诞限定」，按钮上落雪。')],
  now='克制版',xm='热闹版',score='AI 浓度',post='Here\'s the thing about AI — it\'s not just a tool, it\'s a game-changer.',
  limited='🎄 圣诞限定',stamp=('圣诞限定','2026'),shareT='分享图',shareD='一整排彩灯、圣诞树和礼物堆、更密的雪花、印章。版式和信息不变。',
  sws=[('节日装饰','12 月 1 日到 1 月 1 日自动出现'),('页面飘雪','在 X 页面上轻轻飘雪，不挡点击，可单独关')],
  notes=[('比克制版多了什么','彩灯、星星滑块、分数小图标、页面飘雪、分享图上的树和礼物。'),('飘雪是可选的','雪花很淡、很少，不挡点击；系统设置了「减少动态效果」时自动不飘。'),('可以混搭','两版不用整套选。比如界面用克制版，只有分享图用热闹版。'),('分数颜色不变','两版都一样：红色只代表「很可能是 AI 写的」。')]),
'en':dict(title='Holiday touches (festive) · next to the subtle version',sub='Everything in the subtle version plus string lights, falling snow, a star, gifts and a tree. Score colors still don\'t change. Red only means a high score.',
  c=[('Floating button','Santa hat, snow on top and a few flakes drifting around.'),('Post tags','Ornament plus snow, and an icon by score: a snowman for human-like, a gift for unsure, a robot for AI-like.'),('Note card','Snow, holly, string lights under the title, and the score knob becomes a star.'),('Ingredient report','Same snow and lights, a hat on the avatar, a "Holiday edition" mark and snow on the button.')],
  now='Subtle',xm='Festive',score='AI score',post='Here\'s the thing about AI — it\'s not just a tool, it\'s a game-changer.',
  limited='🎄 Holiday edition',stamp=('HOLIDAY EDITION','2026'),shareT='Share image',shareD='Lights all along the top, a tree and gifts, denser snow and the stamp. Layout and content unchanged.',
  sws=[('Holiday decorations','Shows from Dec 1 to Jan 1'),('Snow on the page','Light snowfall over X. Never blocks clicks. Has its own switch.')],
  notes=[('What it adds','Lights, a star knob, score icons, page snow, and a tree with gifts on the share image.'),('Snowfall is optional','Flakes are faint and few and never block clicks. Off automatically with reduced motion.'),('Mix and match','You don\'t have to pick a full set. For example subtle UI with the festive share image.'),('Score colors untouched','Same in both: red only means "very likely AI".')]),
}
def flk(pts,col=None): return ''.join(f'<span class="yfl" style="left: {x}px; top: {y}px; width: {s}px; height: {s}px; opacity: {o}{"; color: "+col if col else ""}">{FLAKE}</span>' for x,y,s,o in pts)

for CUR,pre in [('zh',''),('en','E')]:
    X_=XL2[CUR]
    def cap(i): n,(t,d)=i+1,X_['c'][i]; return f'<div class="cap" style="min-height: 84px"><b><i>{n}</i>{t}</b>{d}</div>'
    dk=dock(active=True,pos=False)
    dk1=dk.replace('<button class="fab2"','<button class="fab2" style="overflow: visible"').replace(LOGO(32),LOGO(32)+HAT,1)
    dk2=dk1.replace('<button class="fab2"',SNOW(64,16,5).replace('class="xsnow"','class="xsnow" style="left: 4px; top: -9px"')+'<button class="fab2"',1)
    c1=f'<div class="xcol" style="width: 250px">{cap(0)}<div class="xbox yscene">{flk([(18,20,18,.9),(120,14,12,.7),(210,60,20,.8),(30,150,14,.7),(196,190,16,.8),(108,236,12,.6),(150,120,10,.6)])}<div class="xcmp" style="justify-content: space-around; padding: 14px 0 4px; position: relative"><div>{dk1}<span>{X_["now"]}</span></div><div>{dk2}<span>{X_["xm"]}</span></div></div></div></div>'
    def ch(n,fest):
        lv=min(4,n//20); b=f'<button class="chip"><span class="sd c{lv} orn"></span>{X_["score"]} <b>{n}</b></button>'
        if not fest: return b
        ic='⛄' if n<40 else '🎁' if n<80 else '🤖'
        return f'<span class="ychip">{SNOW(70,9,n)}{b}<span class="yic">{ic}</span></span>'
    c2=f'<div class="xcol" style="width: 300px">{cap(1)}<div class="xbox"><div class="xposttxt">{X_["post"]}</div><div class="xcmp" style="margin-top: 6px; gap: 22px; align-items: flex-start"><div style="align-items: flex-start"><div class="xchips">{ch(88,0)}{ch(44,0)}{ch(6,0)}</div><span>{X_["now"]}</span></div><div style="align-items: flex-start"><div class="xchips">{ch(88,1)}{ch(44,1)}{ch(6,1)}</div><span>{X_["xm"]}</span></div></div></div></div>'
    lt=f'<div class="ylt">{LIGHTS(400)}</div>'
    star=lambda p: f'<span class="ystar" style="left: {p}%">{STAR}</span>'
    note=f'''<div class="fx rel" style="width: 400px">{SNOW(360,30,7)}<span class="xholly" style="right: 56px; top: -4px; width: 40px">{HOLLY}</span><div class="fh">{LOGO(32)}<b>{X_["score"]}</b><span class="sp"></span><button class="cb">{X}</button></div>{lt}
<div class="pn"><div class="vd"><span class="big">88</span><div class="vt"><small>{"这条帖子的 AI 浓度" if CUR=="zh" else "AI score for this post"}</small><span class="pill l4">{"很可能是 AI 写的" if CUR=="zh" else "Very likely AI"} 🤖</span></div></div>
<div class="trk">{star(88)}</div><div class="ends2"><span>⛄ {"像人写的" if CUR=="zh" else "Human-like"}</span><span>{"像 AI 写的" if CUR=="zh" else "AI-like"} 🤖</span></div></div>
<ul class="evs2"><li class="on"><q>Here's the thing about AI</q><small>{"模板化的开头" if CUR=="zh" else "Templated opener"}</small></li><li><q>it's a game-changer</q><small>{"常见 AI 套话" if CUR=="zh" else "Common AI phrase"}</small></li></ul></div>'''
    c3=f'<div class="xcol" style="width: 290px">{cap(2)}{note}</div>'
    t4=L('titles')[4][1]
    rp=report().replace('<div class="fx rel" style="width: 400px">',f'<div class="fx rel" style="width: 400px">{SNOW(360,30,11)}<span class="xholly" style="right: 104px; top: -4px; width: 40px">{HOLLY}</span>',1)
    rp=rp.replace('<div class="pn"><div class="qwho">',lt+'<div class="pn"><div class="qwho">',1)
    rp=rp.replace('<span class="qa"></span>',f'<span class="qa" style="position: relative; overflow: visible">{HAT.replace("class=\"xhat\"","class=\"xhat\" style=\"width: 26px; left: -8px; top: -11px\"")}</span>',1)
    rp=rp.replace(f'<div class="qttl qt4">{t4}</div>',f'<div class="qttl qt4">{t4}<span style="font: 500 13px var(--ui); margin-left: 10px; padding: 3px 9px; border-radius: 999px; background: color-mix(in srgb, #1f7a5c 14%, transparent); color: #1f7a5c; vertical-align: middle; letter-spacing: 0">{X_["limited"]}</span></div>',1)
    rp=rp.replace('<span class="knob" style="left: 86%"></span>',star(86),1)
    rp=rp.replace('<div class="qbtns"><button class="prim">',f'<div class="qbtns" style="position: relative">{SNOW(200,12,4).replace("class=\"xsnow\"","class=\"xsnow\" style=\"left: 24px; top: -3px\"")}<button class="prim">🎁 ',1)
    pill=chip('done').replace('<span class="sd c4">','<span class="sd c4 orn">')
    c4=f'<div class="xcol" style="width: 290px">{cap(3)}<div class="xbox" style="padding: 6px 16px 14px"><span class="ychip">{SNOW(84,9,2)}{pill}<span class="yic">🤖</span></span></div>{rp}</div>'
    tags=''.join(tagchip(i) for i in [0,1,3])
    flakes=''.join(f'<span class="xflake" style="left: {x}px; top: {y}px; width: {s}px; height: {s}px; opacity: {o}">{FLAKE}</span>' for x,y,s,o in [(250,290,34,.9),(392,150,20,.7),(236,214,16,.6),(60,250,26,.75),(410,330,26,.6),(330,470,18,.7),(150,150,14,.6),(40,140,18,.7),(110,330,14,.6),(200,120,22,.6),(420,60,16,.7),(30,420,22,.6),(270,400,12,.7),(170,250,12,.5)])
    hill='<svg class="xhill" viewBox="0 0 470 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40C80 10 150 14 235 34s160 14 235-14V70H0z" fill="rgba(255,255,255,.28)"/><path d="M0 56C90 30 170 40 250 52s150 6 220-10V70H0z" fill="#fff"/></svg>'
    share=f'''<div class="xshare"><div class="qshare"><div class="qlf">{flakes}<span class="ytree">{TREE}</span>{hill}{HAT.replace('class="xhat"','class="xhat2"')}<div class="xstamp" style="font-size: {15 if CUR=='zh' else 12}px">{X_["stamp"][0]}<small>{X_["stamp"][1]}</small></div><div class="qwho"><span class="qa"></span><div><b>Growth Mindset</b><small>@growthdaily</small></div></div>
<div class="qk" style="position: relative; z-index: 2">{L("shareWho")}</div><div class="qtt" style="position: relative; z-index: 2; font-size: {104 if CUR=='zh' else 76}px">{t4}</div><div class="qsc" style="position: relative; z-index: 2; margin-bottom: 44px"><b>86</b><span>{L("avg")}</span></div></div>
<div class="qrt" style="padding-top: 64px; position: relative"><div class="qtags">{tags}</div><p class="qroast" style="margin: 0">{L("roast")}</p><div class="qlblbox">{lbl()}</div>
<div class="qft">{LOGO(28)}<b>{L("brand")}</b><span>· {L("shareTail")}</span><span style="margin-left: auto; margin-right: 150px">{L("by")}</span></div><span class="ygifts">{GIFT("#e0304a","#f2be1a")}{GIFT("#1f7a5c","#f2be1a")}{GIFT("#3b8bf6","#f2be1a")}</span></div>{LIGHTS(1200).replace('class="xlights"','class="xlights" style="left: 0; top: 8px; z-index: 4"')}</div></div>'''
    sw=''.join(f'<div class="xbox" style="margin-top: 10px"><div class="xsw"><span>{a}<small>{b}</small></span><i></i></div></div>' for a,b in X_['sws'])
    tl=f'<div class="ytl" style="margin-top: 10px">{flk([(14,10,14,.9),(90,36,10,.7),(170,8,16,.8),(214,70,12,.7),(50,84,12,.6),(130,96,18,.7)])}<div class="xposttxt" style="position: relative; font-size: 13px; line-height: 19px">{X_["post"]}</div>{ch(88,1)}</div>'
    left=f'<div class="xcol" style="width: 250px"><div class="cap"><b><i>5</i>{X_["shareT"]}</b>{X_["shareD"]}</div>{sw}{tl}</div>'
    notes=''.join(f'<div><b>{a}</b>{b}</div>' for a,b in X_['notes'])
    H=1600
    board(pre+'X2.dc.html',X_['title'],f'<div class="fl"><h1>{X_["title"].split(" · ")[0]}<span>{X_["sub"]}</span></h1><div class="xrow">{c1}{c2}{c3}{c4}</div><div class="xrow" style="margin-top: 44px">{left}{share}</div><div class="xnotes">{notes}</div></div>')
    for q in (f'{S}/{pre}X2.dc.html', f'prev-{pre}X2.html'):
        x=open(q).read().replace('height: 900px',f'height: {H}px').replace('"height":900',f'"height":{H}')
        if CUR=='en': x=x.replace('lang="zh-CN"','lang="en"')
        open(q,'w').write(x)
print('ok')
