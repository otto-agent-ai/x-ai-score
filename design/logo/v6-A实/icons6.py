import sys; sys.path.insert(0,'.')
from icons5 import flat_glass
def solid(p,tint):
    s=flat_glass(p,tint=tint,shadow=False,caustic=False)
    return s.replace('fill="url(#'+p+'dip)" opacity=".9"','fill="url(#'+p+'dip)"')
VARIANTS=[
 ('C1','七分透', lambda p: solid(p,.72)),
 ('C2','九分实', lambda p: solid(p,.9)),
]
