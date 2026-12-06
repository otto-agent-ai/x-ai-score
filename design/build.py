import re
tpl=open('tl.tpl').read()
base=open('base.css').read()
def page(name, css, slots, overlay, popup, caption, hl=False, body_bg='#f7f9f9'):
    t=tpl
    if hl:
        for p in ["game-changer","fast-paced landscape","unlocks productivity","elevates creativity","fosters seamless collaboration","The real question isn't IF you adapt","总而言之","赋能个人成长的关键抓手","值得注意的是","底层逻辑"]:
            t=t.replace(p,f'<mark class="hl">{p}</mark>',1)
    for k,v in slots.items(): t=t.replace(k,v)
    html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{base}
body{{background:{body_bg}}}
{css}</style></head><body><div class="stage"><div class="cap">{caption}</div>
<div class="tl" style="position:relative"><div class="tl-head"><b>为你推荐</b><span>正在关注</span></div>{t}{overlay}</div>{popup}</div></body></html>'''
    open(f'{name}.html','w').write(html)

# ---------------- A: 原生融入 ----------------
A_css='''
.a-chip{display:inline-flex;align-items:center;gap:6px;margin-top:8px;padding:3px 10px 3px 8px;border-radius:999px;font-size:13px;font-weight:500;color:#536471;background:#f7f9f9;border:1px solid #eff3f4}
.a-chip b{font-weight:700;color:#0f1419;font-variant-numeric:tabular-nums}
.a-chip.on{background:#fff;border-color:#cfd9de;box-shadow:0 0 0 3px rgba(29,155,240,.15)}
.a-dot{width:8px;height:8px;border-radius:50%}
.lo{background:#00ba7c}.mi{background:#ffad1f}.hi{background:#f4212e}
.a-pop{position:absolute;left:68px;top:300px;width:320px;background:#fff;border-radius:16px;padding:16px;box-shadow:rgba(101,119,134,.2) 0 0 15px,rgba(101,119,134,.15) 0 0 3px 1px;z-index:5}
.a-pop .k{font-size:13px;color:#536471}
.a-pop .big{display:flex;align-items:baseline;gap:8px;margin:2px 0 10px}
.a-pop .big b{font-size:40px;font-weight:800;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.a-pop .big span{font-size:15px;font-weight:700;color:#f4212e}
.seg{display:grid;grid-template-columns:repeat(5,1fr);gap:4px;margin-bottom:14px}.seg i{height:6px;border-radius:3px;background:#eff3f4}
.seg i.f{background:#f4212e}
.a-pop ul{margin:0;padding:0;list-style:none;font-size:14px;line-height:20px}
.a-pop li{padding:6px 0;border-top:1px solid #eff3f4;display:flex;gap:8px}.a-pop li:before{content:"";flex:none;width:4px;height:4px;border-radius:50%;background:#536471;margin-top:8px}
.a-pop .ft{margin-top:10px;font-size:12px;color:#8b98a5}
.a-panel{position:absolute;right:-300px;bottom:40px;width:272px;background:#fff;border-radius:16px;padding:14px 16px;box-shadow:rgba(101,119,134,.2) 0 0 15px,rgba(101,119,134,.15) 0 0 3px 1px}
.a-panel .row{display:flex;justify-content:space-between;align-items:center}
.a-panel .t{font-size:15px;font-weight:800}.a-panel .n{font-size:28px;font-weight:800;font-variant-numeric:tabular-nums}
.hist{display:flex;align-items:flex-end;gap:3px;height:44px;margin:10px 0 6px}.hist i{flex:1;border-radius:2px 2px 0 0}
.a-panel .sub{font-size:13px;color:#536471}
.tg{display:flex;justify-content:space-between;align-items:center;font-size:14px;margin-top:12px;padding-top:10px;border-top:1px solid #eff3f4}
.sw{width:36px;height:20px;border-radius:10px;background:#1d9bf0;position:relative}.sw:after{content:"";position:absolute;right:2px;top:2px;width:16px;height:16px;border-radius:50%;background:#fff}
.sw.off{background:#cfd9de}.sw.off:after{right:auto;left:2px}
.pp{width:340px;align-self:flex-start;margin-top:40px;margin-left:300px;background:#fff;border-radius:16px;box-shadow:rgba(101,119,134,.2) 0 0 15px,rgba(101,119,134,.15) 0 0 3px 1px;overflow:hidden}
.pp h3{margin:0;padding:16px;font-size:20px;font-weight:800;display:flex;justify-content:space-between;align-items:center}
.pp .sec{padding:12px 16px;border-top:1px solid #eff3f4}
.pp .lab{font-size:13px;color:#536471;margin-bottom:6px}
.seg2{display:flex;background:#eff3f4;border-radius:999px;padding:3px}.seg2 span{flex:1;text-align:center;padding:6px 0;border-radius:999px;font-size:14px;font-weight:600;color:#536471}.seg2 .on{background:#fff;color:#0f1419;box-shadow:0 1px 2px rgba(0,0,0,.1)}
.inp{border:1px solid #cfd9de;border-radius:6px;padding:10px 12px;font-size:15px;color:#0f1419;display:flex;justify-content:space-between}.inp em{font-style:normal;color:#00ba7c;font-size:13px;font-weight:600}
.opt{display:flex;justify-content:space-between;padding:8px 0;font-size:15px}.opt small{color:#536471;font-size:13px}.rad{width:18px;height:18px;border-radius:50%;border:2px solid #cfd9de}.rad.on{border:5px solid #1d9bf0}
.pp .foot{padding:12px 16px;border-top:1px solid #eff3f4;font-size:13px;color:#536471;display:flex;justify-content:space-between}
'''
def achip(n,c,on=False): return f'<div><span class="a-chip{" on" if on else ""}"><span class="a-dot {c}"></span>AI 浓度 <b>{n}</b></span></div>'
hist=''.join(f'<i style="height:{h}%;background:{c}"></i>' for h,c in [(20,'#00ba7c'),(45,'#00ba7c'),(70,'#00ba7c'),(35,'#00ba7c'),(30,'#ffad1f'),(50,'#ffad1f'),(25,'#ffad1f'),(40,'#f4212e'),(60,'#f4212e'),(90,'#f4212e')])
A_over=f'''<div class="a-pop"><div class="k">AI 浓度 · 帖子</div><div class="big"><b>86</b><span>很可能是 AI 写的</span></div>
<div class="seg"><i class="f"></i><i class="f"></i><i class="f"></i><i class="f"></i><i></i></div>
<ul><li>模板化开头 “Here's the thing”，结尾设问</li><li>✅ emoji 分点、三段排比</li><li>大词堆叠：game-changer、seamless、elevate</li></ul>
<div class="ft">Claude Opus 5.5 判断 · 仅供参考</div></div>
<div class="a-panel"><div class="row"><span class="t">本页 AI 浓度</span><span class="n">52</span></div><div class="hist">{hist}</div>
<div class="sub">已检测 24 条 · <b style="color:#f4212e">6 条</b>高浓度</div>
<div class="tg">隐藏高浓度内容<span class="sw off"></span></div></div>'''
A_pop='''<div class="pp"><h3>AI 浓度检测<span class="sw"></span></h3>
<div class="sec"><div class="lab">检测方式</div><div class="seg2"><span class="on">Claude 大模型</span><span>本地规则</span></div></div>
<div class="sec"><div class="lab">Anthropic API Key</div><div class="inp">sk-ant-•••••••••••• 4f2a<em>已验证</em></div></div>
<div class="sec"><div class="lab">模型</div>
<div class="opt"><span>Opus 5.5<br><small>最准，默认</small></span><span class="rad on"></span></div>
<div class="opt"><span>Sonnet 5.5<br><small>约一半价格</small></span><span class="rad"></span></div>
<div class="opt"><span>Haiku 5.5<br><small>最便宜</small></span><span class="rad"></span></div></div>
<div class="foot"><span>今日已检测 312 条</span><span style="color:#1d9bf0;font-weight:600">清空缓存</span></div></div>'''
page('a',A_css,{'SLOT_POST':achip(86,'hi',True),'SLOT_QUOTE':achip(9,'lo'),'SLOT_R1':achip(4,'lo'),'SLOT_R2':achip(78,'hi')},A_over,A_pop,'方向 A · 原生融入：像 X 自带的功能')

# ---------------- B: 浓度试管 ----------------
B_css='''
body{background:#000}
.tl{background:#000;border-color:#2f3336;color:#e7e9ea}.tl-head{border-color:#2f3336}.tl-head b{color:#e7e9ea}.tl-head span,.meta,.acts{color:#71767b}.meta b{color:#e7e9ea}
.tw{border-color:#2f3336}.quote{border-color:#2f3336}
.b-badge{display:inline-flex;align-items:center;gap:7px;margin-top:8px;padding:3px 10px 3px 4px;border-radius:999px;background:#16181c;border:1px solid #2f3336;font:600 13px/1 ui-monospace,"SF Mono",Menlo,monospace;color:#e7e9ea}
.vial{width:18px;height:18px;border-radius:50%;border:1.5px solid #3e4144;position:relative;overflow:hidden;background:#0b0c0e}
.vial i{position:absolute;left:0;right:0;bottom:0;border-radius:0}
.b-badge small{font:500 11px -apple-system,system-ui,sans-serif;color:#71767b}
.b-pop{position:absolute;left:68px;top:300px;width:330px;background:rgba(22,24,28,.92);backdrop-filter:blur(12px);border:1px solid #2f3336;border-radius:20px;padding:18px;color:#e7e9ea;box-shadow:0 20px 50px rgba(0,0,0,.6);z-index:5;display:flex;gap:16px}
.bigvial{width:64px;height:120px;border-radius:32px;border:2px solid #3e4144;position:relative;overflow:hidden;flex:none;background:#0b0c0e}
.bigvial i{position:absolute;left:0;right:0;bottom:0;height:86%;background:linear-gradient(180deg,#ff3d81,#a855f7)}
.bigvial i:before{content:"";position:absolute;left:-10%;right:-10%;top:-5px;height:10px;border-radius:50%;background:rgba(255,255,255,.25)}
.b-pop .n{font:700 44px/1 ui-monospace,"SF Mono",Menlo,monospace;letter-spacing:-.04em}.b-pop .n sup{font-size:18px}
.b-pop .v{font-size:14px;font-weight:700;color:#ff5c93;margin:4px 0 10px}
.b-pop .tags{display:flex;flex-wrap:wrap;gap:6px}.b-pop .tags span{font-size:12px;padding:3px 8px;border-radius:999px;background:#202327;color:#c4c8cc}
.b-pop .ft{font-size:11px;color:#71767b;margin-top:10px}
.b-tube{position:absolute;right:-92px;top:120px;width:44px;height:420px;border-radius:22px;border:2px solid #2f3336;background:#0b0c0e;overflow:hidden}
.b-tube i{position:absolute;left:0;right:0;bottom:0;height:52%;background:linear-gradient(180deg,#f59e0b,#14b8a6)}
.b-tube i:before{content:"";position:absolute;left:-10%;right:-10%;top:-5px;height:10px;border-radius:50%;background:rgba(255,255,255,.25)}
.b-tube b{position:absolute;left:0;right:0;top:12px;text-align:center;font:700 14px ui-monospace,Menlo,monospace;color:#e7e9ea}
.b-tick{position:absolute;right:-54px;width:10px;height:3px;border-radius:2px}
.b-tlab{position:absolute;right:-120px;top:552px;width:100px;text-align:center;font-size:12px;color:#71767b;line-height:1.4}
.pp{width:340px;align-self:flex-start;margin-top:40px;margin-left:80px;background:#16181c;border:1px solid #2f3336;border-radius:20px;color:#e7e9ea;overflow:hidden}
.pp .hero{padding:20px;background:radial-gradient(120% 120% at 0% 0%,rgba(168,85,247,.35),transparent 60%),radial-gradient(120% 120% at 100% 100%,rgba(20,184,166,.3),transparent 60%)}
.pp .hero h3{margin:0;font-size:18px}.pp .hero p{margin:4px 0 0;font-size:13px;color:#a1a6ab}
.pp .sec{padding:12px 20px;border-top:1px solid #2f3336}.pp .lab{font-size:12px;color:#71767b;margin-bottom:6px;letter-spacing:.04em}
.seg2{display:flex;background:#0b0c0e;border-radius:12px;padding:3px}.seg2 span{flex:1;text-align:center;padding:7px 0;border-radius:10px;font-size:13px;color:#71767b}.seg2 .on{background:#2a2d31;color:#fff}
.inp{background:#0b0c0e;border:1px solid #2f3336;border-radius:10px;padding:9px 12px;font:13px ui-monospace,Menlo,monospace;color:#c4c8cc}
.chips{display:flex;gap:6px}.chips span{flex:1;text-align:center;padding:8px 0;border-radius:10px;border:1px solid #2f3336;font-size:13px}.chips .on{border-color:#a855f7;background:rgba(168,85,247,.12)}
.leg{display:flex;justify-content:space-between;font-size:11px;color:#71767b;margin-top:6px}.grad{height:6px;border-radius:3px;background:linear-gradient(90deg,#14b8a6,#f59e0b,#ff3d81,#a855f7)}
'''
def col(n):
    return '#14b8a6' if n<40 else ('#f59e0b' if n<70 else 'linear-gradient(180deg,#ff3d81,#a855f7)')
def bb(n,lbl): return f'<div><span class="b-badge"><span class="vial"><i style="height:{n}%;background:{col(n)}"></i></span>{n}%<small>{lbl}</small></span></div>'
ticks=''.join(f'<i class="b-tick" style="top:{120+t}px;background:{c}"></i>' for t,c in [(40,'#ff3d81'),(90,'#14b8a6'),(150,'#14b8a6'),(210,'#ff3d81'),(260,'#f59e0b'),(330,'#14b8a6'),(380,'#ff3d81')])
B_over='''<div class="b-pop"><div class="bigvial"><i></i></div><div><div class="n">86<sup>%</sup></div><div class="v">高浓度 · 很可能是 AI 写的</div>
<div class="tags"><span>模板化开头</span><span>emoji 分点</span><span>三段排比</span><span>大词堆叠</span><span>结尾设问</span></div>
<div class="ft">帖子 · Claude Opus 5.5 · 仅供参考</div></div></div>
<div class="b-tube"><i></i><b>52</b></div>'''+ticks+'<div class="b-tlab">本页浓度<br>24 条</div>'
B_pop='''<div class="pp"><div class="hero"><h3>AI 浓度检测</h3><p>今天替你看了 312 条，其中 41 条浓度偏高</p></div>
<div class="sec"><div class="lab">检测方式</div><div class="seg2"><span class="on">Claude 大模型</span><span>本地规则</span></div></div>
<div class="sec"><div class="lab">API KEY</div><div class="inp">sk-ant-••••••••••••4f2a  ✓</div></div>
<div class="sec"><div class="lab">模型</div><div class="chips"><span class="on">Opus 5.5</span><span>Sonnet 5.5</span><span>Haiku 5.5</span></div></div>
<div class="sec"><div class="lab">色阶</div><div class="grad"></div><div class="leg"><span>人写</span><span>存疑</span><span>AI</span></div></div></div>'''
page('b',B_css,{'SLOT_POST':bb(86,'帖子'),'SLOT_QUOTE':bb(9,'引用'),'SLOT_R1':bb(4,'评论'),'SLOT_R2':bb(78,'评论')},B_over,B_pop,'方向 B · 浓度试管：把“浓度”画成液面高度',body_bg='#000')

# ---------------- C: 编辑批注 ----------------
C_css='''
.tw .bd{position:relative}
.c-rule{position:absolute;left:-10px;top:24px;bottom:40px;width:3px;border-radius:2px}
.c-stamp{position:absolute;right:0;top:0;background:#fff;font:700 11px/1 ui-monospace,"SF Mono",Menlo,monospace;letter-spacing:.04em;padding:4px 6px;border-radius:4px;border:1.5px solid currentColor}
.c-stamp.q{position:static;display:inline-block;margin-top:6px}
.hl{background:none;color:inherit;text-decoration:underline wavy rgba(244,33,46,.55);text-decoration-thickness:1.5px;text-underline-offset:3px}
.c-note{position:absolute;left:612px;top:52px;width:290px;background:#fffdf5;border:1px solid #eee3c4;border-radius:4px;padding:14px 16px;box-shadow:0 8px 24px rgba(80,60,0,.08);font-size:14px;line-height:21px;z-index:5}
.c-note:before{content:"";position:absolute;left:-22px;top:16px;width:22px;border-top:1.5px dashed #e3b9b9}
.c-note h4{margin:0 0 2px;font:700 26px/1.1 "Iowan Old Style","Songti SC","Noto Serif CJK SC",Georgia,serif;color:#c81d29}
.c-note .s{font-size:12px;color:#8a7f66;margin-bottom:10px}
.c-note ol{margin:0;padding-left:18px}.c-note li{margin:4px 0}
.c-note q{quotes:"“" "”";text-decoration:underline wavy rgba(244,33,46,.55);text-underline-offset:3px}
.c-note .ft{margin-top:10px;padding-top:8px;border-top:1px dashed #e6dcc0;font-size:12px;color:#8a7f66}
.c-map{position:absolute;right:-26px;top:0;bottom:60px;width:8px;border-radius:4px;background:#eff3f4}
.c-map i{position:absolute;left:0;right:0;height:6px;border-radius:3px}
.c-mapl{position:absolute;right:-80px;top:-24px;width:120px;white-space:nowrap;text-align:center;font:600 11px ui-monospace,Menlo,monospace;color:#8b98a5}
.pp{width:320px;align-self:flex-start;margin-top:420px;margin-left:300px;background:#fffdf5;border:1px solid #eee3c4;border-radius:6px;box-shadow:0 8px 24px rgba(80,60,0,.08);font-size:14px}
.pp h3{margin:0;padding:16px 18px 12px;font:700 20px "Iowan Old Style","Songti SC","Noto Serif CJK SC",Georgia,serif;display:flex;justify-content:space-between;border-bottom:1px solid #eee3c4}
.pp .sec{padding:10px 18px;border-bottom:1px dashed #eee3c4}.pp .lab{font:600 11px ui-monospace,Menlo,monospace;color:#8a7f66;letter-spacing:.08em;margin-bottom:6px}
.pp .opt{display:flex;gap:8px;align-items:center;padding:3px 0}.pp .box{width:14px;height:14px;border:1.5px solid #0f1419;border-radius:3px}.pp .box.on{background:#0f1419;box-shadow:inset 0 0 0 2px #fffdf5}
.pp .inp{font:13px ui-monospace,Menlo,monospace;border-bottom:1.5px solid #0f1419;padding:4px 0}
.pp .ft{padding:10px 18px;font-size:12px;color:#8a7f66}
.sw{width:32px;height:18px;border-radius:9px;background:#0f1419;position:relative;margin-top:4px}.sw:after{content:"";position:absolute;right:2px;top:2px;width:14px;height:14px;border-radius:50%;background:#fffdf5}
'''
def cc(n): return '#f4212e' if n>=70 else ('#e08a00' if n>=40 else '#00a36c')
def stamp(n,q=False): return f'<span class="c-stamp{" q" if q else ""}" style="color:{cc(n)}">AI {n}</span>'
mp=''.join(f'<i style="top:{t}%;background:{c}"></i>' for t,c in [(8,'#f4212e'),(18,'#00a36c'),(30,'#00a36c'),(41,'#f4212e'),(55,'#e08a00'),(63,'#00a36c'),(77,'#f4212e'),(88,'#00a36c')])
C_over=f'''<div class="c-note"><h4>AI 86</h4><div class="s">帖子 · 很可能是 AI 写的</div>
<ol><li><q>Here's the thing</q> 模板化开头</li><li>✅ 三段排比，节奏过于工整</li><li><q>game-changer</q> <q>seamless</q> 等营销大词</li><li>结尾 <q>not IF … but WHEN</q> 设问</li></ol>
<div class="ft">波浪线 = 判断依据 · Claude Opus 5.5 · 仅供参考</div></div>
<div class="c-map">{mp}</div><div class="c-mapl">本页 52 · 24 条</div>'''
C_pop='''<div class="pp"><h3>AI 浓度检测<span class="sw"></span></h3>
<div class="sec"><div class="lab">检测方式</div><div class="opt"><span class="box on"></span>Claude 大模型</div><div class="opt"><span class="box"></span>本地规则（免 Key）</div></div>
<div class="sec"><div class="lab">API KEY</div><div class="inp">sk-ant-••••••••••••4f2a</div></div>
<div class="sec"><div class="lab">显示</div><div class="opt"><span class="box on"></span>在原文里画出可疑句子</div><div class="opt"><span class="box on"></span>右侧显示本页浓度条</div><div class="opt"><span class="box"></span>折叠 AI 80 以上的内容</div></div>
<div class="ft">今日 312 条 · 模型 Opus 5.5 ›</div></div>'''
rule=lambda n:f'<span class="c-rule" style="background:{cc(n)}"></span>'
page('c',C_css,{'SLOT_POST':rule(86)+stamp(86),'SLOT_QUOTE':stamp(9,True),'SLOT_R1':rule(4)+stamp(4),'SLOT_R2':rule(78)+stamp(78)},C_over,C_pop,'方向 C · 编辑批注：像编辑在页边写批语',hl=True)
