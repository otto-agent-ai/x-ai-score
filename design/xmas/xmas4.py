# 分享逻辑梳理：X4 中文，EX4 英文
import io,contextlib
_src=open('xmas3.py').read()
with contextlib.redirect_stdout(io.StringIO()): exec(_src[:_src.rindex("for CUR,pre in [('zh',''),('en','E')]:")])
CSS += '''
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
  mk='生成分享图',pick='分享哪一张？',o1='成分报告',o2='圣诞祝福',save='保存并复制图片',
  c=[('报告页','只有报告内容。底部：分享报告图 + 重新测。'),('祝福页 · 还没写','点「圣诞祝福」切过来，底部蓝色按钮是「写一条」。'),('祝福页 · 写好了','底部蓝色按钮变成「分享祝福图」，旁边是复制、换一条。'),('一页到底','祝福卡在成分表下面，像一个彩蛋；卡里没有分享按钮。'),('点「生成分享图」','弹出选择：成分报告 / 圣诞祝福。没写祝福时第二项是灰的。')],
  notes=[('为什么推荐 A','看到什么就分享什么，不用多点一步，也不用想「这个按钮分享的是哪张」。面板也短了一半，不用滚动。'),('B 的好处','改动小，所有内容还是一眼滑到底；代价是分享多一步选择。'),('两个方案都做的事','右上角分享图标去掉；祝福卡标题旁的「圣诞限定」去掉；任何时候屏幕上只有一个蓝色主按钮。'),('节日结束后','A 的顶部切换自动消失，回到只有报告的一页；B 少一张卡，选择弹层也不再出现。')]),
'en':dict(title='Share flow cleanup · One share button per screen',sub='The panel has three share entries producing two different images, and the greeting card sits in the middle of the report. Both options below keep a single share button. The top-right share icon and the "Holiday edition" label go away.',
  name='Ingredient report',old='What is confusing today',olds=[('Top-right share icon','report image'),('"Share image" in the greeting card','greeting image'),('"Make share image" at the bottom','report image')],oldp='Three entries, two images. The greeting card sits between the verdict and the ingredients, so it looks like part of the report when it is a separate thing.',
  A='Option A · Two tabs (recommended)',Ad='Report and greeting each get their own tab. One blue button at the bottom always shares the tab you are looking at.',
  B='Option B · One page, choose when sharing',Bd='The greeting card moves to the very bottom and keeps only Copy and Another. One "Make share image" button, then you pick which image.',
  t1='Report',t2='🎄 Greeting',who='Last 12 posts',ttl='Cyborg',ttd='Half them, half AI.',avg='Avg AI score',tr='Traits',ing='Ingredients',
  sr='Share report',sg='Share greeting',re='Re-test',copy='Copy',again='Another',go='🎁 Write one',gp='A Christmas greeting in the voice of their recent posts. See how close it gets.',ai=('AI imitation','Not written by them'),gh='If they wrote a Christmas greeting',
  mk='Make share image',pick='Which one?',o1='Report',o2='Greeting',save='Save and copy image',
  c=[('Report tab','Report content only. Bottom: Share report + Re-test.'),('Greeting tab · empty','Switch to Greeting. The blue button is "Write one".'),('Greeting tab · written','The blue button becomes "Share greeting", next to Copy and Another.'),('One long page','The greeting card sits under Ingredients like a bonus. No share button inside it.'),('Tap "Make share image"','A chooser appears: Report / Greeting. Greeting is greyed out until one is written.')],
  notes=[('Why A','You share what you see. No extra step and no guessing which image a button makes. The panel is half as long, no scrolling.'),('What B keeps','Smaller change, everything still on one scroll. The cost is one extra choice when sharing.'),('In both options','Top-right share icon removed. "Holiday edition" label removed. Only one blue primary button on screen at any time.'),('After the holidays','In A the tabs disappear and the report is a single page again. In B the card and the chooser are gone.')]),
}
for CUR,pre in [('zh',''),('en','E')]:
    Z=XL4[CUR]
    def cap(i): n,(t,d)=i+1,Z['c'][i]; return f'<div class="cap" style="min-height: 66px"><b><i>{n}</i>{t}</b>{d}</div>'
    head=f'<div class="fh">{LOGO(36)}<b>{Z["name"]}</b><span class="sp"></span><button class="cb">{X}</button></div>'
    tabs=lambda k: f'<div class="zt"><span class="{"on" if k==0 else ""}">{Z["t1"]}</span><span class="{"on" if k==1 else ""}">{Z["t2"]}</span></div>'
    who=f'<div class="qwho"><span class="qa"></span><div><b>Jordana Li</b><small>@jordana</small></div><span class="qtg" style="margin-left: auto">{Z["who"]}</span></div>'
    rep=f'<div class="pn">{who}<div class="zbig"><div><b style="color: #8a6a00">{Z["ttl"]}</b><div class="zsub">{Z["ttd"]}</div></div><div style="text-align: right"><em>55</em><div class="zsub">{Z["avg"]}</div></div></div></div>'
    tr=f'<div class="pn"><div class="zh5">{Z["tr"]}</div><div class="zsk" style="width: 70%; height: 22px; border-radius: 999px"></div><div class="zsk" style="margin-top: 14px"></div><div class="zsk" style="width: 82%"></div></div>'
    ing=f'<div class="pn"><div class="zh5">{Z["ing"]}</div><div class="zbarc"><i style="flex: 55; background: #e0245e"></i><i style="flex: 30; background: #17a08a"></i><i style="flex: 10; background: #f58a1f"></i><i style="flex: 5; background: #e0245e"></i></div><div class="zsk" style="width: 90%; margin-top: 12px"></div></div>'
    ai=f'<div class="gai">🤖 <b>{Z["ai"][0]}</b>· {Z["ai"][1]}</div>'
    gq=f'<div class="gq" style="margin-top: 10px; font-size: 14px; line-height: 20px">{G_X}</div>{ai}'
    bar=lambda *b: '<div class="zbar">'+''.join(b)+'</div>'
    P=lambda t: f'<button class="prim">{t}</button>'
    Sx=lambda t,ic='': f'<button class="sec">{ic}{t}</button>'
    fx=lambda inner,extra='': f'<div class="fx rel" style="width: 400px">{SNOW(360,30,13)}{head}{inner}{extra}</div>'
    a1=fx(tabs(0)+rep+tr+ing+bar(P(Z['sr']),Sx(Z['re'])))
    a2=fx(tabs(1)+f'<div class="pn"><div class="gh">{Z["gh"]}</div><p class="gp" style="margin-bottom: 0">{Z["gp"]}</p></div>'+bar(P(Z['go'])))
    a3=fx(tabs(1)+f'<div class="pn"><div class="gh">{Z["gh"]}</div>{gq}</div>'+bar(P(Z['sg']),Sx(Z['copy'],COPY),Sx(Z['again'])))
    gcard=f'<div class="pn"><div class="gh">🎄 {Z["gh"]}</div>{gq}<div class="gbt"><button>{COPY}{Z["copy"]}</button><button>{Z["again"]}</button></div></div>'
    b1=fx(rep+ing+gcard+bar(P(Z['mk']),Sx(Z['re'])))
    sheet=f'<div class="zdim"></div><div class="zsheet"><div class="zh5" style="font-size: 16px; margin: 0">{Z["pick"]}</div><div class="zop"><div class="on"><u style="background: linear-gradient(135deg,#fff3c4,#ffd7a8)"></u>{Z["o1"]}</div><div><u style="background: linear-gradient(165deg,#2a9470,#14533f)"></u>{Z["o2"]}</div></div><button class="prim" style="width: 100%; box-sizing: border-box; text-align: center">{Z["save"]}</button></div>'
    b2=fx(rep+ing+gcard+bar(P(Z['mk']),Sx(Z['re'])),sheet)
    col=lambda i,k: f'<div class="xcol" style="width: 290px">{cap(i)}{k}</div>'
    olds=''.join(f'<div><b>{a}</b><s>{b}</s></div>' for a,b in Z['olds'])
    oldc=f'<div class="xcol" style="width: 300px"><span class="ztag g">{Z["old"]}</span><div class="zold">{olds}</div><p class="zp" style="margin-top: 12px">{Z["oldp"]}</p></div>'
    sec=lambda tag,t,d,cols,g='': f'<div style="margin-top: 34px"><div style="display: flex; gap: 40px; align-items: flex-start"><div class="xcol" style="width: 300px"><span class="ztag {g}">{t.split(" · ")[0]}</span><h2 class="zh2">{t.split(" · ")[1]}</h2><p class="zp">{d}</p>{tag}</div>{cols}</div></div>'
    rowA=sec(f'<div style="margin-top: 22px">{oldc}</div>',Z['A'],Z['Ad'],col(0,a1)+col(1,a2)+col(2,a3))
    rowB=sec('',Z['B'],Z['Bd'],col(3,b1)+col(4,b2),'g')
    notes=''.join(f'<div><b>{a}</b>{b}</div>' for a,b in Z['notes'])
    H=1420
    board(pre+'X4.dc.html',Z['title'],f'<div class="fl"><h1>{Z["title"].split(" · ")[0]}<span>{Z["sub"]}</span></h1>{rowA}{rowB}<div class="xnotes">{notes}</div></div>')
    for q in (f'{S}/{pre}X4.dc.html', f'prev-{pre}X4.html'):
        x=open(q).read().replace('height: 900px',f'height: {H}px').replace('"height":900',f'"height":{H}')
        if CUR=='en': x=x.replace('lang="zh-CN"','lang="en"')
        open(q,'w').write(x)
print('ok')
