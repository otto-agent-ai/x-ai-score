# 圣诞小元素画板：X1 中文，EX1 英文
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('persona.py').read())

HAT='<svg class="xhat" viewBox="0 0 48 40" aria-hidden="true"><path d="M7 30C8 14 20 5 32 7c7 1.200 11 6 13 13l-6 3c-2-5-5-7-9-6 4 4 6 9 6 14z" fill="#e0304a"/><path d="M7 30C8 14 20 5 32 7c-9 2-16 10-17 23z" fill="#c2203a"/><rect x="3" y="28" width="36" height="9" rx="4.500" fill="#fff"/><circle cx="43" cy="22" r="5" fill="#fff"/></svg>'
def SNOW(w,h=22,seed=0):
    # 顶部积雪：一条带垂坠的白色雪帽
    import random; r=random.Random(seed); x=0; d=f'M0 0H{w}V{h*.35:.1f}'
    pts=[]; x=w
    while x>0:
        step=r.randint(26,54); dip=r.choice([.5,.62,.8,1,.55]); nx=max(0,x-step)
        d+=f'Q{(x+nx)/2:.1f} {h*dip*1.5:.1f} {nx:.1f} {h*.35:.1f}'; x=nx
    return f'<svg class="xsnow" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true"><path d="{d}Z" fill="#fff"/></svg>'
FLAKE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M12 2v20M3.300 7l17.400 10M3.300 17l17.400-10M12 5.500l-2.500-2M12 5.500l2.500-2M12 18.500l-2.500 2M12 18.500l2.500 2M6.400 8.800l-3-.6M6.400 8.800l-1-2.900M17.600 15.200l3 .6M17.600 15.200l1 2.900M6.400 15.200l-3 .6M6.400 15.200l-1 2.900M17.600 8.800l3-.6M17.600 8.800l1-2.900"/></svg>'
HOLLY='<svg class="xholly" viewBox="0 0 40 30" aria-hidden="true"><path d="M19 16C13 6 6 5 1 8c3 2 2 5 5 6-2 2 0 5 3 5 3 1 7 0 10-3z" fill="#1f7a5c"/><path d="M21 16c6-10 13-11 18-8-3 2-2 5-5 6 2 2 0 5-3 5-3 1-7 0-10-3z" fill="#2a9470"/><circle cx="17" cy="19" r="3.600" fill="#e0304a"/><circle cx="23" cy="19" r="3.600" fill="#e0304a"/><circle cx="20" cy="14.500" r="3.600" fill="#f0455e"/></svg>'
def LIGHTS(w):
    cols=['#e0304a','#e8b04a','#1f7a5c','#3b8bf6']; n=w//56; s=f'<path d="M0 4Q{w/2} 34 {w} 4" fill="none" stroke="#3a4250" stroke-width="1.500"/>'
    for i in range(1,n):
        t=i/n; x=w*t; y=4+2*30*t*(1-t)
        s+=f'<rect x="{x-2:.1f}" y="{y:.1f}" width="4" height="4" rx="1" fill="#3a4250"/><ellipse cx="{x:.1f}" cy="{y+9:.1f}" rx="4.500" ry="6" fill="{cols[i%4]}"/>'
    return f'<svg class="xlights" width="{w}" height="36" viewBox="0 0 {w} 36" aria-hidden="true">{s}</svg>'

CSS += '''
/* ---------- 圣诞小元素 ---------- */
.xrow{display:flex;gap:44px;margin-top:34px;align-items:flex-start}
.xcol{display:flex;flex-direction:column;gap:14px}
.xbox{position:relative;background:var(--bg);border:1px solid var(--line);border-radius:16px;padding:18px 20px 20px}
.xcmp{display:flex;gap:28px;align-items:flex-end}
.xcmp>div{display:flex;flex-direction:column;align-items:center;gap:10px;font:12px/1 var(--ui);color:var(--sub)}
.xwrap{position:relative;display:inline-block}
.xhat{position:absolute;width:30px;left:-9px;top:-13px;transform:rotate(-16deg);filter:drop-shadow(0 1px 1px rgba(16,24,40,.25));z-index:2}
.xsnow{position:absolute;left:20px;top:0;filter:drop-shadow(0 1.500px 1px rgba(16,24,40,.13));pointer-events:none;z-index:2}
.xclip{position:relative;overflow:hidden;border-radius:28px}
.xholly{position:absolute;width:34px;z-index:3}
/* 小彩球：圆点上面加一个金色的挂扣，颜色仍然是分数的颜色 */
.sd.orn{position:relative;width:10px;height:10px;margin-top:3px}
.sd.orn:before{content:"";position:absolute;left:3px;top:-3px;width:4px;height:3px;border-radius:1px 1px 0 0;background:#e8b04a}
.sd.orn:after{content:"";position:absolute;left:2px;top:2px;width:3px;height:3px;border-radius:50%;background:rgba(255,255,255,.7)}
.xchips{display:flex;flex-direction:column;gap:2px;align-items:flex-start}
.xposttxt{font:15px/21px -apple-system,"PingFang SC",system-ui,sans-serif;color:var(--ink)}
.xstamp{position:absolute;right:30px;top:30px;transform:rotate(8deg);border:2.500px solid rgba(255,255,255,.9);color:#fff;border-radius:12px;padding:7px 12px;font:600 15px/1.25 var(--ui);text-align:center;letter-spacing:.06em}
.xstamp small{display:block;font-size:11px;font-weight:400;letter-spacing:.14em;opacity:.9}
.xshare{position:relative;zoom:.8;width:1200px;height:675px}
.xshare .qshare{position:absolute;left:0;top:0}
.xshare .qlf{position:relative}
.xflake{position:absolute;color:rgba(255,255,255,.55)}
.xhill{position:absolute;left:0;bottom:0;width:470px;height:70px}
.xshare .xlights{position:absolute;left:470px;top:0}
.xshare .xhat2{position:absolute;left:28px;top:22px;width:50px;transform:rotate(-16deg);z-index:3;filter:drop-shadow(0 2px 2px rgba(0,0,0,.25))}
.xnotes{margin-top:34px;font:14px/22px var(--ui);color:var(--sub);display:grid;grid-template-columns:repeat(4,1fr);gap:8px 32px}
.xnotes b{color:var(--ink);font-weight:600;display:block}
.xsw{display:flex;align-items:center;justify-content:space-between;font:15px var(--ui);color:var(--ink);padding:4px 0}
.xsw i{width:44px;height:26px;border-radius:999px;background:var(--pri);position:relative;flex:none}
.xsw i:after{content:"";position:absolute;right:3px;top:3px;width:20px;height:20px;border-radius:50%;background:#fff}
.xsw small{display:block;font-size:12px;color:var(--sub);margin-top:2px}
'''

XL={
'zh':dict(title='圣诞小元素 · 12 月限定装饰',sub='只加形状，不改颜色：红黄绿在插件里代表分数高低，所以圣诞装饰用帽子、积雪、彩球挂扣这些形状来做，分数的颜色保持原样。',
  c=[('悬浮按钮','logo 戴一顶圣诞帽，其他不变，不挡分数角标。'),('帖子标签','分数圆点变成小彩球，多了一个金色挂扣，颜色还是分数的颜色。'),('批注卡片','卡片顶部积雪，右上角一小枝冬青，内容区不动。'),('成分报告','主页入口和报告卡片同样处理，称号旁加「圣诞限定」。')],
  now='平时',xm='圣诞版',score='AI 浓度',post='Here\'s the thing about AI — it\'s not just a tool, it\'s a game-changer.',
  limited='圣诞限定',stamp=('圣诞限定','2026'),shareT='分享图',shareD='左边落雪和雪地，头像戴帽子，右上一串彩灯，加一枚「圣诞限定」印章。版式和信息不变。',
  sw=('节日装饰','12 月 1 日到 1 月 1 日自动出现，可以随时关掉'),
  notes=[('可以关','设置里多一个「节日装饰」开关，默认打开，过了元旦自动消失。'),('不飘雪','不做满屏飘雪的动画，免得挡住帖子、影响阅读。想要的话可以只在悬浮按钮上加。'),('不改分数颜色','红色仍然只代表「很可能是 AI 写的」，不会因为圣诞变多。'),('深色模式','积雪和帽子在深色背景下同样适用，雪的颜色略微调暗。')]),
'en':dict(title='Holiday touches · December only',sub='Shapes only, no recoloring. Red, amber and green already mean score levels here, so the holiday look comes from a hat, snow and ornament caps. Score colors stay as they are.',
  c=[('Floating button','The logo wears a Santa hat. Nothing else changes and the score badge stays clear.'),('Post tags','The score dot becomes a small ornament with a gold cap. Its color is still the score color.'),('Note card','Snow along the top edge and a sprig of holly. The content is untouched.'),('Ingredient report','Same treatment for the profile entry and the report, plus a "Holiday edition" mark.')],
  now='Regular',xm='Holiday',score='AI score',post='Here\'s the thing about AI — it\'s not just a tool, it\'s a game-changer.',
  limited='Holiday edition',stamp=('HOLIDAY EDITION','2026'),shareT='Share image',shareD='Snow and a snowy hill on the left, a hat on the avatar, string lights top right and a "Holiday edition" stamp. Layout and content unchanged.',
  sw=('Holiday decorations','Shows from Dec 1 to Jan 1. Turn it off anytime.'),
  notes=[('Can be turned off','A "Holiday decorations" switch in settings, on by default, gone after New Year.'),('No falling snow','No full-page snow animation, so posts stay readable. It could be limited to the floating button if you want it.'),('Score colors untouched','Red still only means "very likely AI". Christmas adds no extra red.'),('Dark mode','Snow and hat work on dark backgrounds too, with slightly dimmer snow.')]),
}

for CUR,pre in [('zh',''),('en','E')]:
    X_=XL[CUR]
    def cap(i): n,(t,d)=i+1,X_['c'][i]; return f'<div class="cap" style="min-height: 64px"><b><i>{n}</i>{t}</b>{d}</div>'
    dk=dock(active=True,pos=False)
    dk_x=dk.replace('<button class="fab2"','<button class="fab2" style="overflow: visible"').replace(LOGO(32),LOGO(32)+HAT,1)
    c1=f'<div class="xcol" style="width: 250px">{cap(0)}<div class="xbox"><div class="xcmp" style="justify-content: space-around; padding: 14px 0 4px"><div>{dk}<span>{X_["now"]}</span></div><div>{dk_x}<span>{X_["xm"]}</span></div></div></div></div>'
    def ch(n,orn): lv=min(4,n//20); return f'<button class="chip"><span class="sd c{lv}{" orn" if orn else ""}"></span>{X_["score"]} <b>{n}</b></button>'
    c2=f'<div class="xcol" style="width: 300px">{cap(1)}<div class="xbox"><div class="xposttxt">{X_["post"]}</div><div class="xcmp" style="margin-top: 6px; gap: 22px; align-items: flex-start"><div style="align-items: flex-start"><div class="xchips">{ch(88,0)}{ch(44,0)}{ch(6,0)}</div><span>{X_["now"]}</span></div><div style="align-items: flex-start"><div class="xchips">{ch(88,1)}{ch(44,1)}{ch(6,1)}</div><span>{X_["xm"]}</span></div></div></div></div>'
    # 批注卡片
    note=f'''<div class="fx rel" style="width: 400px">{SNOW(360,24,7)}<span class="xholly" style="right: 56px; top: -4px">{HOLLY}</span><div class="fh">{LOGO(32)}<b>{X_["score"]}</b><span class="sp"></span><button class="cb">{X}</button></div>
<div class="pn"><div class="vd"><span class="big">88</span><div class="vt"><small>{"这条帖子的 AI 浓度" if CUR=="zh" else "AI score for this post"}</small><span class="pill l4">{"很可能是 AI 写的" if CUR=="zh" else "Very likely AI"}</span></div></div>
<div class="trk"><span class="knob" style="left: 88%"></span></div><div class="ends2"><span>{"像人写的" if CUR=="zh" else "Human-like"}</span><span>{"像 AI 写的" if CUR=="zh" else "AI-like"}</span></div></div>
<ul class="evs2"><li class="on"><q>Here's the thing about AI</q><small>{"模板化的开头" if CUR=="zh" else "Templated opener"}</small></li><li><q>it's a game-changer</q><small>{"常见 AI 套话" if CUR=="zh" else "Common AI phrase"}</small></li></ul></div>'''
    note=note.replace('class="hb l4"','')
    c3=f'<div class="xcol" style="width: 290px">{cap(2)}{note}</div>'
    rp=report().replace('<div class="fx rel" style="width: 400px">',f'<div class="fx rel" style="width: 400px">{SNOW(360,24,11)}',1)
    t4=L('titles')[4][1]
    rp=rp.replace(f'<div class="qttl qt4">{t4}</div>',f'<div class="qttl qt4">{t4}<span style="font: 500 13px var(--ui); margin-left: 10px; padding: 3px 9px; border-radius: 999px; background: color-mix(in srgb, #1f7a5c 14%, transparent); color: #1f7a5c; vertical-align: middle; letter-spacing: 0">{X_["limited"]}</span></div>',1)
    pill=chip('done').replace('<span class="sd c4">','<span class="sd c4 orn">')
    c4=f'<div class="xcol" style="width: 290px">{cap(3)}<div class="xbox" style="padding: 6px 16px 14px">{pill}</div>{rp}</div>'
    # 分享图
    tags=''.join(tagchip(i) for i in [0,1,3])
    flakes=''.join(f'<span class="xflake" style="left: {x}px; top: {y}px; width: {s}px; height: {s}px; opacity: {o}">{FLAKE}</span>' for x,y,s,o in [(250,290,34,.9),(392,150,20,.7),(236,214,16,.6),(60,250,26,.75),(410,330,26,.6),(330,470,18,.7),(150,150,14,.6)])
    hill='<svg class="xhill" viewBox="0 0 470 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40C80 10 150 14 235 34s160 14 235-14V70H0z" fill="rgba(255,255,255,.28)"/><path d="M0 56C90 30 170 40 250 52s150 6 220-10V70H0z" fill="#fff"/></svg>'
    share=f'''<div class="xshare"><div class="qshare"><div class="qlf">{flakes}{hill}{HAT.replace('class="xhat"','class="xhat2"')}<div class="xstamp" style="font-size: {15 if CUR=='zh' else 12}px">{X_["stamp"][0]}<small>{X_["stamp"][1]}</small></div><div class="qwho"><span class="qa"></span><div><b>Growth Mindset</b><small>@growthdaily</small></div></div>
<div class="qk" style="position: relative">{L("shareWho")}</div><div class="qtt" style="position: relative; font-size: {104 if CUR=='zh' else 76}px">{t4}</div><div class="qsc" style="position: relative; margin-bottom: 44px"><b>86</b><span>{L("avg")}</span></div></div>
<div class="qrt" style="padding-top: 60px"><div class="qtags">{tags}</div><p class="qroast" style="margin: 0">{L("roast")}</p><div class="qlblbox">{lbl()}</div>
<div class="qft">{LOGO(28)}<b>{L("brand")}</b><span>· {L("shareTail")}</span><span style="margin-left: auto">{L("by")}</span></div></div>{LIGHTS(730)}</div></div>'''
    sw=f'<div class="xbox" style="margin-top: 14px"><div class="xsw"><span>{X_["sw"][0]}<small>{X_["sw"][1]}</small></span><i></i></div></div>'
    left=f'<div class="xcol" style="width: 250px"><div class="cap"><b><i>5</i>{X_["shareT"]}</b>{X_["shareD"]}</div>{sw}</div>'
    notes=''.join(f'<div><b>{a}</b>{b}</div>' for a,b in X_['notes'])
    H=1600
    board(pre+'X1.dc.html',X_['title'],f'<div class="fl"><h1>{X_["title"].split(" · ")[0]}<span>{X_["sub"]}</span></h1><div class="xrow">{c1}{c2}{c3}{c4}</div><div class="xrow" style="margin-top: 44px">{left}{share}</div><div class="xnotes">{notes}</div></div>')
    for q in (f'{S}/{pre}X1.dc.html', f'prev-{pre}X1.html'):
        x=open(q).read().replace('height: 900px',f'height: {H}px').replace('"height":900',f'"height":{H}')
        if CUR=='en': x=x.replace('lang="zh-CN"','lang="en"')
        open(q,'w').write(x)
print('ok')
