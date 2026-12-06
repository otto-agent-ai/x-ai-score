# 草稿检测画板：D1 中文，ED1 英文
exec(open('tags25.py').read())
src = open('states4.py').read()
exec(src[:src.index("exec(open('bridge.py')")])
exec(open('bridge.py').read())
exec(open('flows.py').read())

CSS += '''
/* ---------- 发帖草稿框 ---------- */
.dcmp{background:var(--bg);border:1px solid var(--line);border-radius:16px;padding:12px 14px 10px;font-family:-apple-system,"PingFang SC","Segoe UI",system-ui,sans-serif;color:var(--ink);box-shadow:0 8px 24px -12px rgba(16,24,40,.18)}
.dcmp .dtop{display:flex;justify-content:space-between;align-items:center;font-size:13px;color:var(--blue);font-weight:700;margin-bottom:10px}
.dcmp .dtop span:first-child{color:var(--ink);font-weight:400;font-size:16px}
.dcmp .drow{display:flex;gap:10px}
.dcmp .dav{width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#6cf,#36c);flex:none}
.dcmp .daud{display:inline-block;border:1px solid var(--edge);border-radius:999px;padding:1px 10px;font-size:12px;font-weight:700;color:var(--blue)}
.dcmp .dtxt{font-size:15px;line-height:21px;margin-top:8px;white-space:pre-line}
.dcmp .dtxt.ph{color:var(--sub);font-size:17px}
.dcmp .drep{font-size:12px;font-weight:700;color:var(--blue);margin-top:12px;padding-bottom:10px;border-bottom:1px solid var(--line)}
.dcmp .dbar{display:flex;align-items:center;gap:12px;margin-top:10px}
.dcmp .dbar i{width:16px;height:16px;border-radius:4px;border:1.6px solid var(--blue);opacity:.75}
.dcmp .dbar b{margin-left:auto;background:var(--ink);color:var(--bg);border-radius:999px;padding:6px 15px;font-size:13px}
.dcmp .chip{margin-top:12px}
.dmix{width:9px;height:9px;border-radius:50%;flex:none;background:conic-gradient(var(--s0),var(--s1),var(--s2),var(--s3),var(--s4),var(--s0))}
.chip .dold{font-family:"Barlow Condensed",system-ui,sans-serif;font-weight:600;font-size:17px;text-decoration:line-through;opacity:.5}
.dnote{margin-top:26px;font:14px/22px var(--ui);color:var(--sub);display:grid;grid-template-columns:repeat(4,1fr);gap:8px 32px}

.pill.l3{background:color-mix(in srgb,var(--s3) 14%,transparent);color:#a8520a}
.dflc .cap{min-height:62px}
.dnote div b{color:var(--ink);font-weight:600;display:block}
'''

LANGS={
'zh':dict(hl='zh-CN',title='草稿检测 · 发帖前先测一下自己',
  sub='在 X 的发帖框里（弹出的撰写窗口和首页顶部的输入框）多一个小标签。点一下才检测，不会边打字边发请求。',
  drafts='草稿',aud='所有人',rep='所有人可以回复',post='发帖',
  txt='Here\'s the thing about coding benchmarks — they\'re not just numbers, they\'re a mirror.\n\n1/ Consistency matters more than a brilliant first response.\n\n2/ Recovery cost is the real bill.\n\nThe real question isn\'t which model wins. It\'s how much work you still do.',
  txt2='coding benchmarks 涨得挺猛，但我还是有点怀疑它们跟实际干活的关系。\n\n1/ 第一条回复再惊艳，30 条消息后把项目约束忘了也白搭\n\n2/ agent 跑挂了，亏的不只是 token，还得自己捋它改了啥',
  entry='测测这条草稿',wait='正在检测…',score='AI 浓度',edited='改过了，重新测',
  st=[('还没测','写够 30 个字，输入框下面出现这个小标签。'),('检测中','圆点闪烁，通常几秒出结果。'),('出结果','标签显示分数，像 AI 的句子在草稿里划线。点标签看依据。'),('改完再测','草稿一改，划线消失，标签变成「重新测」，旧分数划掉。')],
  card=('这条草稿的 AI 浓度','偏 AI','开头结尾都是模板句式，换成自己的说法会更像人。',[('Here\'s the thing about coding benchmarks','模板化的开头'),('they\'re not just numbers, they\'re a mirror','「不是 X 而是 Y」句式'),('The real question isn\'t which model wins','结尾设问套路')],'由 DeepSeek 判断，仅供参考'),
  notes=[('只在你点的时候检测','草稿不会自动上传。'),('不改你的草稿','划线只是显示效果，不会写进帖子。'),('两个发帖框都支持','撰写弹窗和首页顶部输入框，回复框也一样。'),('规则和帖子一致','用同一套大模型或本地规则打分。')]),
'en':dict(hl='en',title='Draft check · test your own post before sending',
  sub='A small tag inside X\'s composer (the compose dialog and the box at the top of Home). It only runs when you click, never while you type.',
  drafts='Drafts',aud='Everyone',rep='Everyone can reply',post='Post',
  txt='Here\'s the thing about coding benchmarks — they\'re not just numbers, they\'re a mirror.\n\n1/ Consistency matters more than a brilliant first response.\n\n2/ Recovery cost is the real bill.\n\nThe real question isn\'t which model wins. It\'s how much work you still do.',
  txt2='coding benchmarks keep going up but idk how much of that shows up in real work\n\n1/ a great first reply means nothing if it forgets the project rules 30 messages in\n\n2/ when an agent run dies you also pay to figure out what it touched',
  entry='Check this draft',wait='Checking…',score='AI score',edited='Edited, check again',
  st=[('Not checked','Once the draft passes 30 characters, this tag appears under the text.'),('Checking','The dot pulses. Usually takes a few seconds.'),('Result','The tag shows the score and AI-sounding lines get underlined. Click the tag for the reasons.'),('Edit and re-check','Any edit clears the underlines. The tag offers a re-check and strikes the old score.')],
  card=('AI score for this draft','Leans AI','Templated opener and closer. Say it your own way.',[('Here\'s the thing about coding benchmarks','Templated opener'),('they\'re not just numbers, they\'re a mirror','"Not X but Y" pattern'),('The real question isn\'t which model wins','Formulaic closing question')],'Judged by DeepSeek, for reference only'),
  notes=[('Runs only when you click','Drafts are never sent automatically.'),('Your draft stays untouched','Underlines are display only and never end up in the post.'),('Works in both composers','The compose dialog, the Home box, and reply boxes.'),('Same rules as posts','Scored by the same model or local rules.')]),
}
def L(k): return LANGS[CUR][k]

def composer(txt, chip, ph=False):
    bar=''.join('<i></i>' for _ in range(5))
    return f'''<div class="dcmp"><div class="dtop"><span>✕</span><span>{L("drafts")}</span></div>
<div class="drow"><span class="dav"></span><div style="flex: 1; min-width: 0"><span class="daud">{L("aud")} ⌄</span>
<div class="dtxt">{txt}</div>{chip}
<div class="drep">{L("rep")}</div></div></div>
<div class="dbar">{bar}<b>{L("post")}</b></div></div>'''

def card():
    t,pill,summ,evs,by=L('card')
    li=''.join(f'<li{" class=\"on\"" if i==0 else ""}><q>{q}</q><small>{w}</small></li>' for i,(q,w) in enumerate(evs))
    ends=('像人写的','像 AI 写的') if CUR=='zh' else ('Human-like','AI-like')
    return f'''<div class="fx rel" style="width: 400px"><div class="fh">{LOGO(32)}<b>{L("score")}</b><span class="sp"></span><button class="cb">{RF}</button><button class="cb">{X}</button></div>
<div class="pn"><div class="vd"><span class="big">72</span><div class="vt"><small>{t}</small><span class="pill l3">{pill}</span></div></div>
<div class="trk"><span class="knob" style="left: 72%"></span></div><div class="ends2"><span>{ends[0]}</span><span>{ends[1]}</span></div><p class="sum2">{summ}</p></div>
<ul class="evs2">{li}</ul><div class="ff"><span>{by}</span></div></div>'''

for CUR,pre in [('zh',''),('en','E')]:
    t=L('txt')
    marked=t
    for i,(q,_) in enumerate(L('card')[3]):
        marked=marked.replace(q,f'<span class="hb l3{" on" if i==0 else ""}">{q}</span>',1)
    c1=f'<button class="chip"><span class="dmix"></span>{L("entry")}</button>'
    c2=f'<button class="chip"><span class="sd c2" style="opacity: .5"></span>{L("wait")}</button>'
    c3=f'<button class="chip on"><span class="sd c3"></span>{L("score")} <b>72</b></button>'
    c4=f'<button class="chip"><span class="sd"></span>{L("edited")} <span class="dold">72</span></button>'
    st=L('st')
    def col(n,tt,d,inner): return f'<div class="flc dflc" style="width: 302px"><div class="cap"><b><i>{n}</i>{tt}</b>{d}</div>{inner}</div>'
    cols=col(1,*st[0],composer(t,c1))+col(2,*st[1],composer(t,c2))+col(3,*st[2],composer(marked,c3)+card())+col(4,*st[3],composer(L('txt2'),c4))
    notes=''.join(f'<div><b>{a}</b>{b}</div>' for a,b in L('notes'))
    board(pre+'D1.dc.html',L('title'),f'<div class="fl"><h1>{L("title").split(" · ")[0]}<span>{L("sub")}</span></h1><div class="fls" style="gap: 36px">{cols}</div><div class="dnote" style="margin-top: 36px">{notes}</div></div>')
    for q in (f'{S}/{pre}D1.dc.html', f'prev-{pre}D1.html'):
        x=open(q).read().replace('height: 900px','height: 1240px').replace('"height":900','"height":1240')
        if CUR=='en': x=x.replace('lang="zh-CN"','lang="en"')
        open(q,'w').write(x)
print('ok')
