import sys; sys.path.insert(0,'.')
from icons3 import star, defs_common, tile

def strip_glass(p, tint=.42, bg=None, dipop=.92, label=''):
    bg = bg or [(0,'#3B9BFF'),(.55,'#58B6FF'),(1,'#9ADCFF')]
    T='translate(450 560) rotate(-38)'
    C='translate(640 430) rotate(28)'
    d=defs_common(p,'#0A5FC4',shade_col='#2B6FD0',shade_op=.22,hl_op=.9)
    d+=f'''
<linearGradient id="{p}tint" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{tint+.18}"/><stop offset=".55" stop-color="#fff" stop-opacity="{tint}"/><stop offset="1" stop-color="#fff" stop-opacity="{tint*.5}"/></linearGradient>
<linearGradient id="{p}dip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2FE0C2"/><stop offset=".3" stop-color="#B9EC4A"/><stop offset=".55" stop-color="#FFD02E"/><stop offset=".78" stop-color="#FF8A3D"/><stop offset="1" stop-color="#FF3E86"/></linearGradient>
<linearGradient id="{p}cglass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset="1" stop-color="#fff" stop-opacity=".10"/></linearGradient>
<linearGradient id="{p}rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".45" stop-color="#fff" stop-opacity=".25"/><stop offset=".8" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity=".95"/></linearGradient>
<linearGradient id="{p}spark" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8FD3FF"/><stop offset="1" stop-color="#1D7BF2"/></linearGradient>
<linearGradient id="{p}cast" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B63D6" stop-opacity=".28"/><stop offset="1" stop-color="#0B63D6" stop-opacity="0"/></linearGradient>
<clipPath id="{p}sc"><rect x="-140" y="-320" width="280" height="640" rx="64" transform="{T}"/></clipPath>
<clipPath id="{p}scl"><rect x="-140" y="-320" width="280" height="640" rx="64"/></clipPath>
<clipPath id="{p}cc"><rect x="-185" y="-235" width="370" height="470" rx="110" transform="{C}"/></clipPath>
<filter id="{p}b20" filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="{p}b40" filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000"><feGaussianBlur stdDeviation="40"/></filter>
'''
    backcard=f'''<g id="{p}card" transform="{C}">
 <rect x="-185" y="-235" width="370" height="470" rx="110" fill="url(#{p}cglass)"/>
 <circle cx="-80" cy="-120" r="46" fill="#fff" opacity=".8"/>
 <rect x="-10" y="-146" width="130" height="34" rx="17" fill="#fff" opacity=".75"/>
 <rect x="-110" y="-30" width="230" height="34" rx="17" fill="#fff" opacity=".6"/>
 <rect x="-110" y="34" width="170" height="34" rx="17" fill="#fff" opacity=".6"/>
</g>'''
    glows=f'''<radialGradient id="{p}w1" cx="200" cy="140" r="560" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<rect id="{p}bgr" width="1024" height="1024" fill="url(#{p}bg)"/>
<rect width="1024" height="1024" fill="url(#{p}w1)"/>'''
    dipshape='M-200 40 C-80 10 60 70 200 30 V340 H-200Z'
    inner=f'''
<!-- soft cast shadow, lighter -->
<path d="M360 440 L1100 1180 L1300 980 L580 260Z" fill="url(#{p}cast)" filter="url(#{p}b40)"/>
<!-- colored light passing through the strip (caustic) -->
<g transform="translate(40 60)" opacity=".55" filter="url(#{p}b40)"><g transform="{T}"><path d="{dipshape}" fill="url(#{p}dip)" clip-path="url(#{p}scl)"/></g></g>
<!-- back glass card -->
{backcard}
<g transform="{C}">
 <rect x="-185" y="-235" width="370" height="470" rx="110" fill="none" stroke="url(#{p}rim)" stroke-width="10"/>
 <rect x="-170" y="-220" width="340" height="440" rx="96" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3"/>
</g>
<!-- FRONT: glass strip with backdrop blur -->
<g clip-path="url(#{p}sc)">
 <use href="#{p}bgr" filter="url(#{p}b20)"/>
 <use href="#{p}card" filter="url(#{p}b20)"/>
 <rect width="1024" height="1024" fill="#fff" opacity=".08"/>
</g>
<g transform="{T}">
 <rect x="-140" y="-320" width="280" height="640" rx="64" fill="url(#{p}tint)" filter="url(#{p}vol)"/>
 <g clip-path="url(#{p}scl)">
  <path d="{dipshape}" fill="url(#{p}dip)" opacity="{dipop}"/>
  <!-- inner glow on liquid -->
  <path d="M-200 40 C-80 10 60 70 200 30 V120 H-200Z" fill="#fff" opacity=".35" filter="url(#{p}b20)"/>
  <path d="M-200 40 C-80 10 60 70 200 30" fill="none" stroke="#fff" stroke-width="10" opacity=".9"/>
  <!-- refraction: bright left edge band + dark right inner edge -->
  <rect x="-128" y="-300" width="26" height="600" rx="13" fill="#fff" opacity=".55" filter="url(#{p}b6)"/>
  <rect x="104" y="-300" width="20" height="600" rx="10" fill="#0B5FD0" opacity=".12" filter="url(#{p}b6)"/>
  <!-- caustic bright spot at bottom -->
  <ellipse cx="60" cy="270" rx="70" ry="26" fill="#fff" opacity=".55" filter="url(#{p}b14)"/>
 </g>
 <!-- crisp glass rim + inner refraction line -->
 <rect x="-140" y="-320" width="280" height="640" rx="64" fill="none" stroke="url(#{p}rim)" stroke-width="10"/>
 <rect x="-124" y="-304" width="248" height="608" rx="50" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="3"/>
 <!-- specular streak -->
 <path d="M-100 -286 Q-118 -260 -118 -200" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>
 <!-- AI sparkle, glassy -->
 <g>
  <path d="{star(0,-150,96)}" fill="url(#{p}spark)" opacity=".92" filter="url(#{p}vol)"/>
  <path d="{star(-14,-166,34)}" fill="#fff" opacity=".7"/>
 </g>
</g>
<!-- tiny glints -->
<path d="{star(820,250,40)}" fill="#fff" opacity=".9"/>
<circle cx="250" cy="820" r="12" fill="#fff" opacity=".6"/>
'''
    return tile(p,bg,glows,inner,d)

VARIANTS=[
 ('A1','通透版', lambda p: strip_glass(p, tint=.42)),
 ('A2','全透明版', lambda p: strip_glass(p, tint=.22, bg=[(0,'#4AA6FF'),(.55,'#6CC0FF'),(1,'#B2E6FF')], dipop=.85)),
]
