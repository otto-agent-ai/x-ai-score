import sys; sys.path.insert(0,'.')
from icons3 import ICONS as I3
from icons4 import VARIANTS as V4
from icons5 import VARIANTS as V5
from icons7 import VARIANTS
from icons3 import ICONS as I3b
ICONS=[("o","v3",dict((k,f) for k,n,f in I3b)["a"])]+[(k.lower(),n,f) for k,n,f in VARIANTS]
import re
def inst(f,k,size,tag):
    s=f(k+tag)
    s=s.replace('<svg ',f'<svg width="{size}" height="{size}" aria-hidden="true" ',1)
    s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    return s
desc_old={
 'a':('方向 A · 试纸','蓝色玻璃底，一条五格浓度试纸叠在半透明帖子卡片上。和插件里的试纸色阶、悬浮按钮图标是一套，辨识度最直接。'),
 'b':('方向 B · 发光帖子','深色底上一只渐变玻璃对话气泡，带眼睛和 AI 星光。像“会说话的帖子”，最有 AI 感，暗色工具栏里最显眼。'),
 'c':('方向 C · 侦探放大镜','青柠绿底，白边贴纸感放大镜，镜片里是大眼睛小角色，镜框一圈五段浓度色。最可爱，最像“检测”。'),
 'd':('方向 D · 浓度烧瓶','浅灰白底，玻璃烧瓶里装着青绿到玫红的渐变液体，上方冒星光。最贴“浓度”二字，气质干净。'),
}
desc={
 'o':('v3 原版（对照）','你选的这一版。'),
 'd1':('D1 · 去掉凸起（推荐）','只去掉立体感：试纸、星标、后面卡片的内高光和内阴影，卡片的亮边，浓度色上的反光线，图标外圈的玻璃亮边都拿掉了。其余不变，蓝色投影保留。'),
 'd2':('D2 · 去凸起 + 去投影','在 D1 上再去掉试纸的投影和斜向长阴影，完全平面。'),
}
cols=''
for k,n,f in ICONS:
    t,d=desc[k]
    sizes=''.join(f'<div class="sz"><div class="sb" style="width: {max(s,16)}px; height: {max(s,16)}px">{inst(f,k,s,"s"+str(s))}</div><span>{s}</span></div>' for s in (128,48,32,16))
    cols+=f'''<section class="col">
<div class="hero">{inst(f,k,300,"h")}</div>
<h2>{t}</h2>
<p>{d}</p>
<div class="sizes">{sizes}</div>
<div class="bar light"><span class="dot"></span><span class="url"></span>{inst(f,k,16,"tl")}<span class="pz"></span></div>
<div class="bar dark"><span class="dot"></span><span class="url"></span>{inst(f,k,16,"td")}<span class="pz"></span></div>
</section>'''
html=f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>Logo A 试纸 · v3 去掉凸起</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
*{{box-sizing:border-box}}
.pg{{width:1440px;height:900px;background:linear-gradient(160deg,#F4F9FF 0%,#DCEBFF 100%);color:#0F1419;font:15px/22px -apple-system,"PingFang SC","Microsoft YaHei",system-ui,sans-serif;padding:48px 56px;display:flex;flex-direction:column;gap:28px}}
.hd h1{{margin:0;font-size:32px;line-height:40px;font-weight:800}}
.hd p{{margin:6px 0 0;color:#536471}}
.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;flex:1}}
.col{{background:rgba(255,255,255,.7);border:1px solid #fff;border-radius:28px;padding:24px;display:flex;flex-direction:column;gap:12px;box-shadow:0 10px 30px rgba(60,100,160,.10)}}
.hero{{display:flex;justify-content:center;padding:4px 0 6px}}
.col h2{{margin:0;font-size:19px;line-height:24px;font-weight:800}}
.col p{{margin:0;color:#536471;font-size:14px;line-height:21px;min-height:63px}}
.sizes{{display:flex;align-items:flex-end;gap:14px}}
.sz{{display:flex;flex-direction:column;align-items:center;gap:4px}}
.sz span{{font-size:12px;color:#536471}}
.sb svg{{display:block}}
.bar{{display:flex;align-items:center;gap:10px;height:34px;border-radius:10px;padding:0 12px}}
.bar.light{{background:#F1F3F4}}
.bar.dark{{background:#202124}}
.bar .dot{{width:12px;height:12px;border-radius:50%;background:#C4C7C5}}
.bar.dark .dot{{background:#5F6368}}
.bar .url{{flex:1;height:20px;border-radius:10px;background:#fff}}
.bar.dark .url{{background:#35363A}}
.bar .pz{{width:16px;height:16px;border-radius:4px;background:#C4C7C5}}
.bar.dark .pz{{background:#5F6368}}
</style>
</helmet>
<div class="pg">
<div class="hd"><h1>Logo A 试纸 · v3 去掉凸起</h1><p>以 v3 原版为基础，只去掉凸起质感（内高光、内阴影、亮边），其他保持不变。下面是 128 / 48 / 32 / 16 实际像素和 Chrome 工具栏效果。</p></div>
<div class="grid">{cols}</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":900}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>'''
open('root/project/L7.dc.html','w').write(html)
# preview with plain html for checking
open('board_preview.html','w').write(html.replace('<x-dc>','').replace('</x-dc>','').replace('<helmet>','').replace('</helmet>',''))
