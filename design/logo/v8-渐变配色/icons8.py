import sys,re; sys.path.insert(0,'.')
from icons7 import noemboss
PAL={
 'e1':[(0,'#5FE6D2'),(.5,'#FFE37A'),(1,'#FF7D93')],   # mint -> lemon -> coral (cleaned original)
 'e2':[(0,'#6EE7F9'),(.5,'#8B8CFF'),(1,'#FF8BC9')],   # cyan -> violet -> pink
 'e3':[(0,'#FFE08A'),(.5,'#FFA07A'),(1,'#FF6B9A')],   # peach -> coral -> rose
 'e4':[(0,'#34D8C8'),(.55,'#7FA8FF'),(1,'#F06BA8')],  # teal -> periwinkle -> rose
}
def recolor(p,stops):
    s=noemboss(p)
    st=''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)
    return re.sub(r'(<linearGradient id="'+p+r'dip"[^>]*>).*?(</linearGradient>)', lambda m:m.group(1)+st+m.group(2), s, flags=re.S)
VARIANTS=[(k.upper(),k,(lambda st: (lambda p: recolor(p,st)))(v)) for k,v in PAL.items()]
