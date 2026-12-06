# 分享逻辑梳理：X4 中文，EX4 英文
import io,contextlib
_src=open('xmas3.py').read()
with contextlib.redirect_stdout(io.StringIO()): exec(_src[:_src.rindex("for CUR,pre in [('zh',''),('en','E')]:")])
CSS += '''
.yw{margin-top:10px;border-radius:12px;padding:10px 12px;background:color-mix(in srgb,#1f7a5c 8%,var(--panel));font-family:var(--ui)}
.yw b{display:block;font:600 12.5px var(--ui);color:#1f7a5c;margin-bottom:5px}
.yw p{margin:0;font:12.5px/19px var(--ui);color:var(--ink);padding-left:16px;position:relative}
.yw p:before{content:"✦";position:absolute;left:0;color:#1f7a5c;font-size:10px}
.gcard .r .yw{margin-top:22px;padding:14px 18px;border-radius:16px;background:#eef6f2}.gcard .r .yw b{font-size:20px;margin-bottom:8px}.gcard .r .yw p{font-size:22px;line-height:33px;padding-left:24px;color:#0f1012}.gcard .r .yw p:before{font-size:14px}

.yo{display:flex;gap:10px;margin:12px 0}
.yo>div{position:relative;flex:1;min-width:0;border-radius:14px;padding:7px 7px 9px;background:var(--field);border:2px solid transparent}
.yo>div.on{border-color:var(--pri);background:color-mix(in srgb,var(--pri) 8%,var(--panel))}
.yo>div.off{opacity:.5}
.yo b{display:block;font:600 14px var(--ui);color:var(--ink);margin:8px 2px 2px}
.yo small{display:block;font:11.5px/15px var(--ui);color:var(--sub);margin:0 2px}

.yo .ck.un{background:var(--panel);color:transparent;border:2px solid var(--line,#c9ced6);box-sizing:border-box}
.yo .ck{position:absolute;right:-7px;top:-7px;width:22px;height:22px;border-radius:50%;background:var(--pri);color:#fff;display:grid;place-items:center;font:700 13px var(--ui);box-shadow:0 0 0 2px var(--panel);z-index:2}
.yth{position:relative;aspect-ratio:16/9;border-radius:8px;overflow:hidden;background:#fff;box-shadow:0 1px 3px rgba(16,24,40,.18);font-family:var(--ui)}
.yth.r{padding:8px 9px;box-sizing:border-box;background:linear-gradient(135deg,#fffaf0,#fff)}
.yth.r .w{display:flex;align-items:center;gap:4px;font:600 7px var(--ui);color:#0f1012}.yth.r .w i{width:11px;height:11px;border-radius:50%;background:linear-gradient(135deg,#ff6b9d,#ffa24d)}
.yth.r .t{display:flex;justify-content:space-between;align-items:flex-end;margin-top:6px}.yth.r .t b{margin:0;font:800 15px/1 var(--ui);color:#8a6a00}.yth.r .t em{font:normal 700 26px/0.9 "Barlow Condensed",var(--ui);color:#0f1012}
.yth.r .k{display:flex;gap:3px;margin-top:6px}.yth.r .k u{height:8px;border-radius:999px;flex:1;text-decoration:none}
.yth.r .br{display:flex;gap:2px;height:5px;margin-top:7px}.yth.r .br i{border-radius:999px}
.yth.g{display:grid;grid-template-columns:44% 1fr}
.yth.g .l{background:linear-gradient(165deg,#2a9470,#14533f);color:#fff;font:800 7.5px/1.2 var(--ui);padding:7px 6px;display:flex;align-items:flex-end;white-space:pre-line}
.yth.g .q{padding:10px 8px 6px;display:flex;flex-direction:column;gap:4px}.yth.g .q i{height:4px;border-radius:2px;background:#d7dce2}.yth.g .q s{margin-top:auto;height:8px;width:80%;border-radius:3px;background:#fff4d6}
.yth.g .tr{position:absolute;right:5px;bottom:4px;font-size:13px}

/* ---------- 分享逻辑梳理 ---------- */
.zt{display:flex;gap:4px;background:var(--field);border-radius:999px;padding:4px;margin:0 0 10px}
.zt span{flex:1;text-align:center;font:500 14px var(--ui);padding:8px 0;border-radius:999px;color:var(--sub);white-space:nowrap}
.zt span.on{background:var(--panel);color:var(--ink);box-shadow:var(--bsh)}
.zbar{display:flex;gap:8px;margin-top:10px;align-items:center}
.zbar .prim{flex:1;box-sizing:border-box;text-align:center;white-space:nowrap}
.zbar .sec{all:unset;display:inline-flex;align-items:center;gap:6px;padding:10px 15px;border-radius:999px;background:var(--panel);box-shadow:var(--bsh);font:14px var(--ui);color:var(--ink);white-space:nowrap}
.zbig{display:flex;align-items:flex-end;justify-content:space-between;margin-top:12px}
.zbig b{font:700 30px/1 var(--ui)}.zbig em{font:normal 700 46px/1 "Barlow Condensed",var(--ui);color:var(--ink)}
.zsub{font:13px var(--ui);color:var(--sub);margin-top:4px}
.zh5{font:500 14px var(--ui);color:var(--ink);margin:0 0 8px}
.zbarc{display:flex;height:10px;border-radius:999px;overflow:hidden;gap:3px}.zbarc i{display:block;border-radius:999px}
.zsk{height:9px;border-radius:5px;background:var(--field);margin-top:8px}
.zsheet{position:absolute;left:0;right:0;bottom:0;background:var(--panel);border-radius:22px 22px 28px 28px;padding:16px;box-shadow:0 -18px 40px -12px rgba(16,24,40,.35);z-index:5}
.zdim{position:absolute;inset:0;background:rgba(15,16,18,.32);border-radius:28px;z-index:4}
.zop{display:flex;gap:10px;margin:12px 0}
.zop div{flex:1;border-radius:14px;padding:8px;background:var(--field);font:500 13px var(--ui);color:var(--ink);text-align:center;border:2px solid transparent}
.zop div.on{border-color:var(--pri);background:color-mix(in srgb,var(--pri) 8%,var(--panel))}
.zop div u{display:block;height:62px;border-radius:9px;margin-bottom:7px;text-decoration:none}
.zold{display:flex;flex-direction:column;gap:8px;font:13px/18px var(--ui);color:var(--sub)}
.zold div{display:flex;align-items:center;gap:8px;background:var(--panel);border-radius:12px;padding:9px 12px;box-shadow:var(--bsh)}
.zold div b{color:var(--ink);font-weight:500;white-space:nowrap}
.zold div s{text-decoration:none;margin-left:auto;font-size:12px;color:#c2410c;white-space:nowrap}
.ztag{display:inline-block;align-self:flex-start;font:600 13px var(--ui);padding:4px 12px;border-radius:999px;background:var(--pri);color:#fff;margin-bottom:8px}
.ztag.g{background:var(--field);color:var(--sub)}
.zh2{font:600 20px var(--ui);color:var(--ink);margin:0 0 4px}.zp{font:14px/21px var(--ui);color:var(--sub);margin:0}
'''
G_X="Merry Christmas! 🎄\n\nMay your tree stay upright, your food be warm, and your notifications quiet.\n\nWishing you a calm, bright holiday."
XL4={
'zh':dict(title='分享逻辑梳理 · 一个页面只留一个分享按钮',sub='现在面板里有三个分享入口，分别出两张不同的图，祝福卡还夹在报告中间。下面两个方案都只留一个分享按钮，右上角的分享图标和「圣诞限定」标签一起去掉。',
  name='成分报告',old='现在的问题',olds=[('右上角分享图标','出报告图'),('祝福卡里的「生成分享图」','出祝福图'),('最底部「生成分享图」','出报告图')],oldp='三个入口、两张图，祝福卡夹在点评和成分之间，看起来像是报告的一部分，其实是另一件事。',
  A='方案 A · 分成两页（推荐）',Ad='报告和祝福各占一页，顶部切换。底部固定一个蓝色按钮，分享的永远是你正在看的这一页。',
  B='方案 B · 还是一页，分享时再选',Bd='祝福卡挪到最下面，卡里只留复制和换一条。底部一个「生成分享图」，点了再选要哪一张。',
  t1='成分报告',t2='🎄 圣诞祝福',who='最近 12 条帖子',ttl='半人半 AI',ttd='一半是本人，一半是 AI。',avg='平均 AI 浓度',tr='特征',ing='成分表',
  sr='分享报告图',sg='分享祝福图',re='重新测',copy='复制',again='换一条',go='🎁 写一条',gp='用 TA 最近发帖的口吻写一句圣诞祝福，看看像不像。',ai=('AI 模仿','不是 TA 本人写的'),gh='如果 TA 来写圣诞祝福',
  mk='生成分享图',pick='分享哪几张？',o1='成分报告',o2='圣诞祝福',save='保存并复制图片',
  c=[('报告页','只有报告内容。底部：分享报告图 + 重新测。'),('祝福页 · 还没写','点「圣诞祝福」切过来，底部蓝色按钮是「写一条」。'),('祝福页 · 写好了','底部蓝色按钮变成「分享祝福图」，旁边是复制、换一条。'),('一页到底','祝福卡在成分表下面，像一个彩蛋；卡里没有分享按钮。'),('点「生成分享图」','弹出选择：成分报告 / 圣诞祝福。没写祝福时第二项是灰的。')],
  notes=[('为什么推荐 A','看到什么就分享什么，不用多点一步，也不用想「这个按钮分享的是哪张」。面板也短了一半，不用滚动。'),('B 的好处','改动小，所有内容还是一眼滑到底；代价是分享多一步选择。'),('两个方案都做的事','右上角分享图标去掉；祝福卡标题旁的「圣诞限定」去掉；任何时候屏幕上只有一个蓝色主按钮。'),('节日结束后','A 的顶部切换自动消失，回到只有报告的一页；B 少一张卡，选择弹层也不再出现。')]),
'en':dict(title='Share flow cleanup · One share button per screen',sub='The panel has three share entries producing two different images, and the greeting card sits in the middle of the report. Both options below keep a single share button. The top-right share icon and the "Holiday edition" label go away.',
  name='Ingredient report',old='What is confusing today',olds=[('Top-right share icon','report image'),('"Share image" in the greeting card','greeting image'),('"Make share image" at the bottom','report image')],oldp='Three entries, two images. The greeting card sits between the verdict and the ingredients, so it looks like part of the report when it is a separate thing.',
  A='Option A · Two tabs (recommended)',Ad='Report and greeting each get their own tab. One blue button at the bottom always shares the tab you are looking at.',
  B='Option B · One page, choose when sharing',Bd='The greeting card moves to the very bottom and keeps only Copy and Another. One "Make share image" button, then you pick which image.',
  t1='Report',t2='🎄 Greeting',who='Last 12 posts',ttl='Cyborg',ttd='Half them, half AI.',avg='Avg AI score',tr='Traits',ing='Ingredients',
  sr='Share report',sg='Share greeting',re='Re-test',copy='Copy',again='Another',go='🎁 Write one',gp='A Christmas greeting in the voice of their recent posts. See how close it gets.',ai=('AI imitation','Not written by them'),gh='If they wrote a Christmas greeting',
  mk='Make share image',pick='Which ones?',o1='Report',o2='Greeting',save='Save and copy image',
  c=[('Report tab','Report content only. Bottom: Share report + Re-test.'),('Greeting tab · empty','Switch to Greeting. The blue button is "Write one".'),('Greeting tab · written','The blue button becomes "Share greeting", next to Copy and Another.'),('One long page','The greeting card sits under Ingredients like a bonus. No share button inside it.'),('Tap "Make share image"','A chooser appears: Report / Greeting. Greeting is greyed out until one is written.')],
  notes=[('Why A','You share what you see. No extra step and no guessing which image a button makes. The panel is half as long, no scrolling.'),('What B keeps','Smaller change, everything still on one scroll. The cost is one extra choice when sharing.'),('In both options','Top-right share icon removed. "Holiday edition" label removed. Only one blue primary button on screen at any time.'),('After the holidays','In A the tabs disappear and the report is a single page again. In B the card and the chooser are gone.')]),
}
XL4B={
'zh':dict(title='分享逻辑梳理 · 一页，分享时再选',sub='按你的更正改成方案 B：报告和祝福还在同一页，祝福卡挪到最下面。整个面板只有一个「生成分享图」按钮，点了以后再选要哪一张，选项直接是两张图的缩略预览加名字。',
  r1=('成分报告','称号、分数、特征、成分表'),r2=('圣诞祝福','TA 口吻的祝福，带「AI 模仿」说明'),r2off='还没写祝福，先在祝福卡里点「写一条」',thT='如果 TA 来写\n圣诞祝福',
  c=[('一页到底','祝福卡在成分表下面，卡里只有复制和换一条，没有分享按钮。'),('点「生成分享图」','弹出两张图的缩略预览，可以多选。写过祝福时默认两张都勾上，按钮是「保存 2 张图」，点一次两张一起下载。'),('只要其中一张','再点一下就取消勾选，蓝框和对勾消失，按钮文字跟着变成那一张的名字。'),('还没写祝福时','第二张是灰的，并写明原因；只勾着成分报告。')],
  why='为什么这像 TA',whyme='为什么这像你',ws=['开头喜欢先来一句短的。','什么都爱凑成三样。','爱拿「在线太久」开玩笑。'],c5=('祝福分享图','引用的祝福下面多一块「为什么这像 TA」，再往下是去不掉的「AI 模仿」说明。'),sk='我让 AI 模仿了 @jordana',sai='AI 模仿 @jordana 的口吻生成，不是本人写的',brand='AI 浓度检测',
  save1='保存成分报告图',save2='保存圣诞祝福图',saveN='保存 2 张图',
  notes=[('缩略图是真的','代码里直接把要保存的那张图缩小放进来，看到的就是会保存的。'),('可以多选','「保存 2 张图 / 保存成分报告图 / 保存圣诞祝福图」，按钮跟着勾选变；一张都没勾时按钮变灰。只存一张时顺手复制到剪贴板，两张一起存时只下载（剪贴板一次只能放一张）。'),('为什么这像 TA','朋友的建议。写祝福时让模型顺手总结 2 到 3 条 TA 的写法特征，只说写法，不评价人；看自己主页时标题是「为什么这像你」。右上角分享图标、卡里的分享按钮、「圣诞限定」标签一起去掉。'),('节日结束后','没有祝福卡，点「生成分享图」直接出报告图，不再弹选择。')]),
'en':dict(title='Share flow cleanup · One page, choose when sharing',sub='Changed to option B as you corrected: report and greeting stay on one page, with the greeting card at the bottom. The panel has a single "Make share image" button. Tapping it shows both images as thumbnail previews with names.',
  r1=('Ingredient report','Title, score, traits, ingredients'),r2=('Christmas greeting','Greeting in their voice, with the "AI imitation" note'),r2off='No greeting yet. Tap "Write one" in the card first',thT='If they wrote\na Christmas\ngreeting',
  c=[('One long page','The greeting card sits under Ingredients with only Copy and Another. No share button inside.'),('Tap "Make share image"','Both images appear as thumbnail previews and you can tick more than one. With a greeting written, both are ticked and the button says "Save 2 images": one tap downloads both.'),('Only want one','Tap a card again to untick it. The blue frame and check go away and the button names the one that is left.'),('No greeting yet','The second one is greyed out with the reason. Only the report is ticked.')],
  why='Why this sounds like them',whyme='Why this sounds like you',ws=['Opens with one short line.','Lists everything in threes.','Dry jokes about being too online.'],c5=('Greeting share image','Under the quoted greeting there is a "Why this sounds like them" block, then the "AI imitation" note that cannot be removed.'),sk='I asked AI to imitate @jordana',sai="AI imitation of @jordana's voice. Not written by them.",brand='AI Score',
  save1='Save report image',save2='Save greeting image',saveN='Save 2 images',
  notes=[('Real thumbnails','In code the actual image is scaled down, so what you see is what gets saved.'),('Multi-select','"Save 2 images / Save report image / Save greeting image": the button follows the ticks and is disabled when nothing is ticked. One image is also copied to the clipboard; two are download-only, since the clipboard holds one image.'),('Why this sounds like them','Your friend\'s idea. While writing, the model also lists 2 to 3 traits of how they write. Writing style only, no judgement of the person. On your own profile the title is "Why this sounds like you". The top-right share icon, the in-card share button and the "Holiday edition" label are removed.'),('After the holidays','No greeting card. "Make share image" saves the report directly, no chooser.')]),
}
for CUR,pre in [('zh',''),('en','E')]:
    Z={**XL4[CUR],**XL4B[CUR]}
    def cap(i): n,(t,d)=i+1,Z['c'][i]; return f'<div class="cap" style="min-height: 84px"><b><i>{n}</i>{t}</b>{d}</div>'
    head=f'<div class="fh">{LOGO(36)}<b>{Z["name"]}</b><span class="sp"></span><button class="cb">{X}</button></div>'
    who=f'<div class="qwho"><span class="qa"></span><div><b>Jordana Li</b><small>@jordana</small></div><span class="qtg" style="margin-left: auto">{Z["who"]}</span></div>'
    rep=f'<div class="pn">{who}<div class="zbig"><div><b style="color: #8a6a00">{Z["ttl"]}</b><div class="zsub">{Z["ttd"]}</div></div><div style="text-align: right"><em>55</em><div class="zsub">{Z["avg"]}</div></div></div></div>'
    ing=f'<div class="pn"><div class="zh5">{Z["ing"]}</div><div class="zbarc"><i style="flex: 55; background: #e0245e"></i><i style="flex: 30; background: #17a08a"></i><i style="flex: 10; background: #f58a1f"></i><i style="flex: 5; background: #e0245e"></i></div><div class="zsk" style="width: 90%; margin-top: 12px"></div></div>'
    ai=f'<div class="gai">🤖 <b>{Z["ai"][0]}</b>· {Z["ai"][1]}</div>'
    why='<div class="yw"><b>'+Z['why']+'</b>'+''.join(f'<p>{w}</p>' for w in Z['ws'])+'</div>'
    gq=f'<div class="gq" style="margin-top: 10px; font-size: 14px; line-height: 20px">{G_X}</div>{why}{ai}'
    bar=lambda *b: '<div class="zbar">'+''.join(b)+'</div>'
    P=lambda t: f'<button class="prim">{t}</button>'
    Sx=lambda t,ic='': f'<button class="sec">{ic}{t}</button>'
    fx=lambda inner,extra='': f'<div class="fx rel" style="width: 400px">{SNOW(360,30,13)}{head}{inner}{extra}</div>'
    gcard=f'<div class="pn"><div class="gh">🎄 {Z["gh"]}</div>{gq}<div class="gbt"><button>{COPY}{Z["copy"]}</button><button>{Z["again"]}</button></div></div>'
    gempty=f'<div class="pn"><div class="gh">🎄 {Z["gh"]}</div><p class="gp">{Z["gp"]}</p><button class="sec" style="all: unset; display: block; text-align: center; padding: 10px; border-radius: 999px; background: var(--field); font: 14px var(--ui)">{Z["go"]}</button></div>'
    thR=f'<div class="yth r"><div class="w"><i></i>Jordana Li</div><div class="t"><b>{Z["ttl"]}</b><em>55</em></div><div class="k"><u style="background: #f3e3d3"></u><u style="background: #e6e0fb"></u><u style="background: #d6f1f3"></u></div><div class="br"><i style="flex: 55; background: #e0245e"></i><i style="flex: 30; background: #17a08a"></i><i style="flex: 10; background: #f58a1f"></i></div></div>'
    thG=f'<div class="yth g"><div class="l">{Z["thT"]}</div><div class="q"><i></i><i style="width: 85%"></i><i style="width: 92%"></i><i style="width: 60%"></i><s></s></div><span class="tr">🎄</span></div>'
    def sheet(sel,off=False):
        ck=lambda k: '<span class=ck>✓</span>' if k in sel else ('' if (k==1 and off) else '<span class="ck un">✓</span>')
        o1=f'<div class="{"on" if 0 in sel else ""}">{ck(0)}{thR}<b>{Z["r1"][0]}</b><small>{Z["r1"][1]}</small></div>'
        o2=f'<div class="{"on" if 1 in sel else ""}{" off" if off else ""}">{ck(1)}{thG}<b>{Z["r2"][0]}</b><small>{Z["r2off"] if off else Z["r2"][1]}</small></div>'
        lab=Z["saveN"] if len(sel)==2 else Z["save2"] if 1 in sel else Z["save1"]
        return f'<div class="zdim"></div><div class="zsheet"><div class="zh5" style="font-size: 16px; margin: 0">{Z["pick"]}</div><div class="yo">{o1}{o2}</div><button class="prim" style="width: 100%; box-sizing: border-box; text-align: center">{lab}</button></div>'
    base=rep+ing+gcard+bar(P(Z['mk']),Sx(Z['re']))
    b1=fx(base); b2=fx(base,sheet({0,1})); b3=fx(base,sheet({1})); b4=fx(rep+ing+gempty+bar(P(Z['mk']),Sx(Z['re'])),sheet({0},True))
    col=lambda i,k: f'<div class="xcol" style="width: 290px">{cap(i)}{k}</div>'
    olds=''.join(f'<div><b>{a}</b><s>{b}</s></div>' for a,b in Z['olds'])
    cols=''.join(col(i,k) for i,k in enumerate([b1,b2,b3,b4]))
    notes=''.join(f'<div><b>{a}</b>{b}</div>' for a,b in Z['notes'])
    hill='<svg class="xhill" viewBox="0 0 470 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40C80 10 150 14 235 34s160 14 235-14V70H0z" fill="rgba(255,255,255,.28)"/><path d="M0 56C90 30 170 40 250 52s150 6 220-10V70H0z" fill="#fff"/></svg>'
    share=f'''<div style="zoom: .78"><div class="gcard"><div class="l"><span class="ytree">{TREE}</span>{hill}<div class="qwho"><span class="qa"></span><div><b>Jordana Li</b><small>@jordana</small></div></div>
<div class="k">{Z["sk"]}</div><div class="t" style="white-space: pre-line{"; font-size: 44px" if CUR=="en" else ""}">{Z["thT"]}</div></div>
<div class="r" style="padding-top: 60px">{LIGHTS(800).replace('class="xlights"','class="xlights" style="position: absolute; left: 0; top: 8px"')}<div class="q" style="font-size: 23px; line-height: 34px">{G_X}</div>{why}<div class="ai" style="margin-top: 16px">🤖 {Z["sai"]}</div>
<div class="ft">{LOGO(28)}<b>{Z["brand"]}</b></div></div></div></div>'''
    row2=f'<div class="xrow" style="margin-top: 44px"><div class="xcol" style="width: 250px"><div class="cap"><b><i>5</i>{Z["c5"][0]}</b>{Z["c5"][1]}</div></div>{share}</div>'
    H=1560
    board(pre+'X4.dc.html',Z['title'],f'<div class="fl"><h1>{Z["title"].split(" · ")[0]}<span>{Z["sub"]}</span></h1><div class="xrow" style="gap: 40px; margin-top: 30px">{cols}</div>{row2}<div class="xnotes">{notes}</div></div>')
    for q in (f'{S}/{pre}X4.dc.html', f'prev-{pre}X4.html'):
        x=open(q).read().replace('height: 900px',f'height: {H}px').replace('"height":900',f'"height":{H}')
        if CUR=='en': x=x.replace('lang="zh-CN"','lang="en"')
        open(q,'w').write(x)
print('ok')
