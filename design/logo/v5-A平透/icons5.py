import sys; sys.path.insert(0,'.')
from icons3 import star

def flat_glass(p, tint=.38, bg=('#3E9CFF','#8FD4FF'), shadow=True, caustic=True):
    T='translate(450 560) rotate(-38)'
    C='translate(640 430) rotate(28)'
    R='filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000"'
    sh = f'<path d="M360 440 L1100 1180 L1300 980 L580 260Z" fill="#0B63D6" opacity=".14" filter="url(#{p}b40)"/>' if shadow else ''
    ca = f'<g transform="translate(40 60)" opacity=".4" filter="url(#{p}b40)"><g transform="{T}"><path d="M-200 40 C-80 10 60 70 200 30 V340 H-200Z" fill="url(#{p}dip)" clip-path="url(#{p}scl)"/></g></g>' if caustic else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">
<defs>
<linearGradient id="{p}bg" x1="0.1" y1="0" x2="0.9" y2="1"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></linearGradient>
<linearGradient id="{p}dip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2FE0C2"/><stop offset=".3" stop-color="#B9EC4A"/><stop offset=".55" stop-color="#FFD02E"/><stop offset=".78" stop-color="#FF8A3D"/><stop offset="1" stop-color="#FF3E86"/></linearGradient>
<linearGradient id="{p}spark" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6CC2FF"/><stop offset="1" stop-color="#1D7BF2"/></linearGradient>
<clipPath id="{p}tile"><rect width="1024" height="1024" rx="232"/></clipPath>
<clipPath id="{p}sc"><rect x="-140" y="-320" width="280" height="640" rx="64" transform="{T}"/></clipPath>
<clipPath id="{p}scl"><rect x="-140" y="-320" width="280" height="640" rx="64"/></clipPath>
<filter id="{p}b20" {R}><feGaussianBlur stdDeviation="20"/></filter>
<filter id="{p}b40" {R}><feGaussianBlur stdDeviation="40"/></filter>
</defs>
<g clip-path="url(#{p}tile)">
<rect id="{p}bgr" width="1024" height="1024" fill="url(#{p}bg)"/>
{sh}
{ca}
<g id="{p}card" transform="{C}">
 <rect x="-185" y="-235" width="370" height="470" rx="110" fill="#fff" opacity=".28"/>
 <circle cx="-80" cy="-120" r="46" fill="#fff" opacity=".75"/>
 <rect x="-10" y="-146" width="130" height="34" rx="17" fill="#fff" opacity=".7"/>
 <rect x="-110" y="-30" width="230" height="34" rx="17" fill="#fff" opacity=".55"/>
 <rect x="-110" y="34" width="170" height="34" rx="17" fill="#fff" opacity=".55"/>
</g>
<g clip-path="url(#{p}sc)">
 <use href="#{p}bgr" filter="url(#{p}b20)"/>
 <use href="#{p}card" filter="url(#{p}b20)"/>
</g>
<g transform="{T}">
 <rect x="-140" y="-320" width="280" height="640" rx="64" fill="#fff" opacity="{tint}"/>
 <g clip-path="url(#{p}scl)"><path d="M-200 40 C-80 10 60 70 200 30 V340 H-200Z" fill="url(#{p}dip)" opacity=".9"/></g>
 <path d="{star(0,-150,96)}" fill="url(#{p}spark)"/>
</g>
</g>
</svg>'''

VARIANTS=[
 ('B1','平透版', lambda p: flat_glass(p)),
 ('B2','极简版', lambda p: flat_glass(p, tint=.45, shadow=False, caustic=False)),
]
