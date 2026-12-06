# 祝福语言规则 + 语言切换：X5 中文，EX5 英文
import io,contextlib
_src=open('xmas4.py').read()
with contextlib.redirect_stdout(io.StringIO()): exec(_src[:_src.rindex("for CUR,pre in [('zh',''),('en','E')]:")])
CSS += '''
.vl{margin-left:auto;display:inline-flex;align-items:center;gap:5px;font:500 12px var(--ui);padding:4px 9px 4px 8px;border-radius:999px;background:var(--field);color:var(--ink);white-space:nowrap}
.vl svg{opacity:.6}.vl.on{box-shadow:0 0 0 2px var(--pri)}
.vdd{position:absolute;right:14px;top:44px;width:230px;background:var(--panel);border-radius:14px;padding:6px;box-shadow:0 14px 34px -8px rgba(16,24,40,.35),0 0 0 1px rgba(16,24,40,.06);z-index:6;font-family:var(--ui)}
.vdd div{display:flex;align-items:center;gap:8px;padding:8px 10px;border-radius:9px;font-size:13.5px;color:var(--ink)}
.vdd div small{display:block;font-size:11.5px;color:var(--sub);margin-top:1px}
.vdd div.on{background:var(--field)}.vdd div u{margin-left:auto;text-decoration:none;color:var(--pri);font-weight:700}
.vdd hr{border:0;border-top:1px solid rgba(16,24,40,.08);margin:4px 6px}
'''
GLOBE='<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.500 3 14.500 0 18M12 3c-3 3.500-3 14.500 0 18"/></svg>'
CH='<svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
G_EN5="Merry Christmas! 🎄\n\nMay your tree stay upright, your food be warm, and your notifications quiet.\n\nWishing you a calm, bright holiday."
G_ZH5="圣诞快乐！🎄\n\n愿你的树不倒，饭是热的，通知是静音的。\n\n祝你过一个安静明亮的节。"
G_MIX="Merry Christmas. 🎄\n\nNo big speech this year. Eat well, sleep in, reply to nobody.\n\nSee you in January."
XL5={
'zh':dict(title='祝福用什么语言 · 自动判断，也能手动换',sub='祝福只写中文或英文两种：TA 主要用中文发帖就写中文，其他任何语言（日语、韩语、西语……）一律写英文。祝福卡标题右边有一个小的语言按钮，可以手动换，换了就重新写一条。',
  auto='自动',en='English',zh='中文',mix='中英混合',gh='如果 TA 来写圣诞祝福',why='为什么这像 TA',
  ws_en=['Opens with one short line.','Lists everything in threes.','Dry jokes about being too online.'],ws_zh=['开头喜欢先来一句短的。','什么都爱凑成三样。','爱拿「在线太久」开玩笑。'],ws_mix=['Keeps it to a few short lines.','Signs off without fuss.','Deadpan about being busy.'],
  ai=('AI 模仿','不是 TA 本人写的'),copy='复制',again='换一条',
  d_auto=('自动','TA 主要用中文就写中文，否则写英文'),d_note='换语言会重新写一条',
  c=[('默认：自动','按钮显示「自动 · English」，表示是插件判断出来的，不是你选的。'),('点开','只有三项：自动、中文、English。'),('手动换成中文','祝福和「为什么这像 TA」一起换成中文，按钮显示「中文」。只对这个账号生效。'),('对方用日语发帖','自动时写英文，按钮显示「自动 · English」。想看中文版可以手动换。')],
  notes=[('规则 1：中文写中文','读到的帖子里中文最多，祝福就写中文。TA 中文里爱夹的英文词会保留，这是 TA 的写法。'),('规则 2：其他都写英文','日语、韩语、西语等任何其他语言，以及看不出主要语言时，都写英文。'),('规则 3：可以手动换','标题右边的语言按钮，自动 / 中文 / English。只对这个账号生效。'),('跟着一起换的','「为什么这像 TA」、复制出来的文字、祝福分享图，都跟着祝福的语言。')]),
'en':dict(title='Greeting language · Auto, with a manual switch',sub='Greetings come in Chinese or English only: Chinese if they mostly post in Chinese, English for every other language (Japanese, Korean, Spanish...). A small language button next to the card title lets you switch, which writes a new greeting.',
  auto='Auto',en='English',zh='中文',mix='Mixed',gh='If they wrote a Christmas greeting',why='Why this sounds like them',
  ws_en=['Opens with one short line.','Lists everything in threes.','Dry jokes about being too online.'],ws_zh=['开头喜欢先来一句短的。','什么都爱凑成三样。','爱拿「在线太久」开玩笑。'],ws_mix=['Keeps it to a few short lines.','Signs off without fuss.','Deadpan about being busy.'],
  ai=('AI imitation','Not written by them'),copy='Copy',again='Another',
  d_auto=('Auto','Chinese if they mostly post in Chinese, otherwise English'),d_note='Switching writes a new greeting',
  c=[('Default: Auto','The button reads "Auto · English", so you can tell the extension picked it, not you.'),('Open it','Three items only: Auto, 中文, English.'),('Switched to Chinese','The greeting and "Why this sounds like them" both switch. The button reads "中文". Applies to this account only.'),('They post in Japanese','On Auto the greeting is in English and the button reads "Auto · English". Switch manually for a Chinese one.')],
  notes=[('Rule 1: Chinese gets Chinese','If most of the posts read are in Chinese, the greeting is in Chinese. English words they habitually drop in are kept.'),('Rule 2: everything else gets English','Japanese, Korean, Spanish or any other language, and unclear cases, get English.'),('Rule 3: manual switch','The language button next to the title: Auto / 中文 / English. Applies to this account only.'),('What follows the language','"Why this sounds like them", copied text and the greeting share image.')]),
}
for CUR,pre in [('zh',''),('en','E')]:
    Z=XL5[CUR]
    def cap(i): n,(t,d)=i+1,Z['c'][i]; return f'<div class="cap" style="min-height: 84px"><b><i>{n}</i>{t}</b>{d}</div>'
    head=f'<div class="fh">{LOGO(36)}<b>{XL4[CUR]["name"]}</b><span class="sp"></span><button class="cb">{X}</button></div>'
    ing=f'<div class="pn"><div class="zh5">{XL4[CUR]["ing"]}</div><div class="zbarc"><i style="flex: 55; background: #e0245e"></i><i style="flex: 30; background: #17a08a"></i><i style="flex: 10; background: #f58a1f"></i><i style="flex: 5; background: #e0245e"></i></div><div class="zsk" style="width: 90%; margin-top: 12px"></div></div>'
    ai=f'<div class="gai">🤖 <b>{Z["ai"][0]}</b>· {Z["ai"][1]}</div>'
    def card(label,text,ws,on=False,dd=''):
        why='<div class="yw"><b>'+Z['why']+'</b>'+''.join(f'<p>{w}</p>' for w in ws)+'</div>'
        return f'<div class="pn" style="position: relative"><div class="gh">🎄 {Z["gh"]}<span class="vl{" on" if on else ""}">{GLOBE}{label}{CH}</span></div>{dd}<div class="gq" style="margin-top: 10px; font-size: 14px; line-height: 20px">{text}</div>{why}{ai}<div class="gbt"><button>{COPY}{Z["copy"]}</button><button>{Z["again"]}</button></div></div>'
    fx=lambda inner: f'<div class="fx rel" style="width: 400px">{SNOW(360,30,13)}{head}{ing}{inner}</div>'
    dd=f'<div class="vdd"><div class="on"><span>{Z["d_auto"][0]}<small>{Z["d_auto"][1]}</small></span><u>✓</u></div><hr><div>中文</div><div>English</div><hr><div style="padding: 4px 10px 6px"><small style="margin: 0">{Z["d_note"]}</small></div></div>'
    k1=fx(card(f'{Z["auto"]} · English',G_EN5,Z['ws_en']))
    k2=fx(card(f'{Z["auto"]} · English',G_EN5,Z['ws_en'],True,dd))
    k3=fx(card('中文',G_ZH5,Z['ws_zh']))
    k4=fx(card(f'{Z["auto"]} · English',G_MIX,Z['ws_mix']))
    cols=''.join(f'<div class="xcol" style="width: 290px">{cap(i)}{k}</div>' for i,k in enumerate([k1,k2,k3,k4]))
    notes=''.join(f'<div><b>{a}</b>{b}</div>' for a,b in Z['notes'])
    H=900
    board(pre+'X5.dc.html',Z['title'],f'<div class="fl"><h1>{Z["title"].split(" · ")[0]}<span>{Z["sub"]}</span></h1><div class="xrow" style="gap: 40px; margin-top: 30px">{cols}</div><div class="xnotes">{notes}</div></div>')
    for q in (f'{S}/{pre}X5.dc.html', f'prev-{pre}X5.html'):
        x=open(q).read().replace('height: 900px',f'height: {H}px').replace('"height":900',f'"height":{H}')
        if CUR=='en': x=x.replace('lang="zh-CN"','lang="en"')
        open(q,'w').write(x)
print('ok')
