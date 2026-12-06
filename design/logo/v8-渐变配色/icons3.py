# v3: one chunky 3D subject per tile, frosted glass layering, volumetric light.
def star(cx,cy,r,k=0.22):
    # chunky 4-point sparkle with rounded concave sides
    a=r*k
    return (f'M{cx} {cy-r} C{cx+a*0.6} {cy-a*1.4} {cx+a*1.4} {cy-a*0.6} {cx+r} {cy} '
            f'C{cx+a*1.4} {cy+a*0.6} {cx+a*0.6} {cy+a*1.4} {cx} {cy+r} '
            f'C{cx-a*0.6} {cy+a*1.4} {cx-a*1.4} {cy+a*0.6} {cx-r} {cy} '
            f'C{cx-a*1.4} {cy-a*0.6} {cx-a*0.6} {cy-a*1.4} {cx} {cy-r}Z')

def defs_common(p, shadow_col, shade_col='#000', shade_op=.22, hl_op=.85, vs=18, vd=14):
    return f'''
<filter id="{p}vol" x="-10%" y="-10%" width="120%" height="120%">
 <feGaussianBlur in="SourceAlpha" stdDeviation="{vs}" result="b"/>
 <feOffset in="b" dx="-{vd}" dy="-{vd}" result="o1"/>
 <feComposite in="SourceAlpha" in2="o1" operator="out" result="e1"/>
 <feFlood flood-color="{shade_col}" flood-opacity="{shade_op}"/><feComposite in2="e1" operator="in" result="s1"/>
 <feOffset in="b" dx="{vd}" dy="{vd}" result="o2"/>
 <feComposite in="SourceAlpha" in2="o2" operator="out" result="e2"/>
 <feFlood flood-color="#fff" flood-opacity="{hl_op}"/><feComposite in2="e2" operator="in" result="s2"/>
 <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="s1"/><feMergeNode in="s2"/></feMerge>
</filter>
<filter id="{p}drop" filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000">
 <feGaussianBlur in="SourceAlpha" stdDeviation="28"/><feOffset dx="18" dy="34" result="o"/>
 <feFlood flood-color="{shadow_col}" flood-opacity=".45"/><feComposite in2="o" operator="in" result="sh"/>
 <feGaussianBlur in="SourceAlpha" stdDeviation="6"/><feOffset dy="6" result="o3"/>
 <feFlood flood-color="{shadow_col}" flood-opacity=".35"/><feComposite in2="o3" operator="in" result="sh2"/>
 <feMerge><feMergeNode in="sh"/><feMergeNode in="sh2"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="{p}b6" filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="{p}b14" filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="{p}b30" filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="{p}b60" filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000"><feGaussianBlur stdDeviation="60"/></filter>
<clipPath id="{p}tile"><rect width="1024" height="1024" rx="232"/></clipPath>
'''

def tile(p, bg, glows, inner, defs, rimc='#fff', rimop=.9, dark=False):
    stops=''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in bg)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">
<defs>
<linearGradient id="{p}bg" x1="0.1" y1="0" x2="0.9" y2="1">{stops}</linearGradient>
<linearGradient id="{p}rimg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{rimc}" stop-opacity="{rimop}"/><stop offset=".5" stop-color="{rimc}" stop-opacity="{rimop*.25}"/><stop offset="1" stop-color="{rimc}" stop-opacity="{rimop*.7}"/></linearGradient>
{defs}
</defs>
<g clip-path="url(#{p}tile)">
<rect width="1024" height="1024" fill="url(#{p}bg)"/>
{glows}
{inner}
<!-- glass tile edge: soft inner bevel -->
<rect x="10" y="10" width="1004" height="1004" rx="224" fill="none" stroke="url(#{p}rimg)" stroke-width="20" filter="url(#{p}b6)"/>
<rect x="4" y="4" width="1016" height="1016" rx="228" fill="none" stroke="url(#{p}rimg)" stroke-width="6"/>
</g>
</svg>'''

# ---------- A · blue · test strip ----------
def strip(p):
    d=defs_common(p,'#0A5FC4',shade_col='#2B6FD0',shade_op=.35,hl_op=.95)
    d+=f'''
<linearGradient id="{p}paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E4F0FF"/></linearGradient>
<linearGradient id="{p}dip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2FD3B8"/><stop offset=".35" stop-color="#B6E04A"/><stop offset=".6" stop-color="#FFC62E"/><stop offset=".8" stop-color="#FF8A3D"/><stop offset="1" stop-color="#FF3E86"/></linearGradient>
<linearGradient id="{p}glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".62"/><stop offset="1" stop-color="#fff" stop-opacity=".22"/></linearGradient>
<linearGradient id="{p}gedge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".5" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity=".8"/></linearGradient>
<linearGradient id="{p}cast" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B63D6" stop-opacity=".45"/><stop offset="1" stop-color="#0B63D6" stop-opacity="0"/></linearGradient>
<linearGradient id="{p}spark" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4FB4FF"/><stop offset="1" stop-color="#1673F0"/></linearGradient>
<clipPath id="{p}sc"><rect x="-140" y="-320" width="280" height="640" rx="64"/></clipPath>
'''
    glows=f'''<radialGradient id="{p}g1" cx="200" cy="150" r="512" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".5" stop-color="#fff" stop-opacity="0.16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><rect width="1024" height="1024" fill="url(#{p}g1)"/>
<radialGradient id="{p}g2" cx="900" cy="960" r="480" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#9AD8FF" stop-opacity=".6"/><stop offset=".5" stop-color="#9AD8FF" stop-opacity="0.27"/><stop offset="1" stop-color="#9AD8FF" stop-opacity="0"/></radialGradient><rect width="1024" height="1024" fill="url(#{p}g2)"/>'''
    inner=f'''
<!-- long diagonal cast shadow -->
<path d="M330 420 L1100 1190 L1300 980 L560 240Z" fill="url(#{p}cast)" filter="url(#{p}b30)"/>
<!-- back: frosted glass card -->
<g transform="translate(640 430) rotate(28)">
 <rect x="-185" y="-235" width="370" height="470" rx="110" fill="url(#{p}glass)" filter="url(#{p}vol)"/>
 <rect x="-185" y="-235" width="370" height="470" rx="110" fill="none" stroke="url(#{p}gedge)" stroke-width="14"/>
 <circle cx="-80" cy="-120" r="46" fill="#fff" opacity=".75"/>
 <rect x="-10" y="-146" width="130" height="34" rx="17" fill="#fff" opacity=".7"/>
 <rect x="-110" y="-30" width="230" height="34" rx="17" fill="#fff" opacity=".55"/>
 <rect x="-110" y="34" width="170" height="34" rx="17" fill="#fff" opacity=".55"/>
</g>
<!-- front: chunky white strip -->
<g transform="translate(450 560) rotate(-38)" filter="url(#{p}drop)">
 <g filter="url(#{p}vol)">
  <rect x="-140" y="-320" width="280" height="640" rx="64" fill="url(#{p}paper)"/>
  <g clip-path="url(#{p}sc)"><path d="M-200 40 C-80 10 60 70 200 30 V320 H-200Z" fill="url(#{p}dip)"/></g>
 </g>
 <g clip-path="url(#{p}sc)"><path d="M-200 40 C-80 10 60 70 200 30" fill="none" stroke="#fff" stroke-width="16" opacity=".7" filter="url(#{p}b6)"/></g>
 <!-- big AI sparkle -->
 <path d="{star(0,-140,96)}" fill="url(#{p}spark)" filter="url(#{p}vol)"/>
 
</g>
'''
    return tile(p,[(0,'#2A8CFF'),(.55,'#3DA9FF'),(1,'#7FD0FF')],glows,inner,d)

# ---------- B · dark · glowing glass bubble ----------
def bubble(p):
    d=defs_common(p,'#000',shade_col='#5B3BD8',shade_op=.55,hl_op=.9,vs=26,vd=20)
    d+=f'''
<linearGradient id="{p}iri" x1="0.05" y1="0" x2="0.8" y2="1"><stop offset="0" stop-color="#58B8FF"/><stop offset=".35" stop-color="#8A73FF"/><stop offset=".65" stop-color="#E58BD5"/><stop offset="1" stop-color="#FFCDA0"/></linearGradient>
<radialGradient id="{p}glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE6D6" stop-opacity=".9"/><stop offset="1" stop-color="#FFE6D6" stop-opacity="0"/></radialGradient>
<radialGradient id="{p}bead" cx=".35" cy=".3" r=".7"><stop offset="0" stop-color="#9C98B5"/><stop offset="1" stop-color="#3A3946"/></radialGradient>
<filter id="{p}sglow" filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000"><feGaussianBlur in="SourceGraphic" stdDeviation="22" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
'''
    P='M330 250 C380 200 460 196 512 230 C560 196 650 196 700 248 C800 250 860 320 856 420 C900 470 900 580 840 630 C810 700 740 730 660 720 L470 720 L380 800 C366 812 346 802 350 784 L366 716 C260 712 180 650 172 560 C130 500 140 420 190 380 C196 300 250 252 330 250Z'
    glows=f'''<radialGradient id="{p}g3" cx="180" cy="120" r="416" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".08"/><stop offset=".5" stop-color="#fff" stop-opacity="0.04"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><rect width="1024" height="1024" fill="url(#{p}g3)"/>'''
    inner=f'''
<ellipse cx="520" cy="770" rx="330" ry="110" fill="url(#{p}glow)" filter="url(#{p}b30)"/>
<!-- dark blob peeking behind -->
<circle cx="360" cy="260" r="110" fill="#4A4A52" filter="url(#{p}vol)"/>
<g filter="url(#{p}drop)">
 <path d="{P}" fill="url(#{p}iri)" filter="url(#{p}vol)"/>
</g>
<!-- frosted sheen + rim -->
<path d="{P}" fill="#fff" opacity=".10"/>
<ellipse cx="380" cy="350" rx="150" ry="70" fill="#fff" opacity=".45" filter="url(#{p}b30)" transform="rotate(-20 380 350)"/>
<!-- white glowing AI sparkle -->
<g filter="url(#{p}sglow)">
 <path d="{star(510,480,150,0.2)}" fill="#fff"/>
 <path d="{star(660,370,52,0.22)}" fill="#fff" opacity=".95"/>
</g>
<!-- glass bead -->
<circle cx="840" cy="840" r="46" fill="url(#{p}bead)" filter="url(#{p}vol)"/>
<circle cx="826" cy="824" r="12" fill="#fff" opacity=".5"/>
'''
    return tile(p,[(0,'#45454B'),(1,'#151517')],glows,inner,d,rimc='#A8A8B2',rimop=.8,dark=True)

# ---------- C · lime · cute magnifier mascot ----------
def lens(p):
    d=defs_common(p,'#3E8A10',shade_col='#000',shade_op=.45,hl_op=.35,vs=20,vd=16)
    d+=f'''
<linearGradient id="{p}ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4A4A54"/><stop offset="1" stop-color="#16161A"/></linearGradient>
<radialGradient id="{p}glassg" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#3A3A44"/><stop offset="1" stop-color="#101014"/></radialGradient>
<linearGradient id="{p}hand" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4A4A54"/><stop offset="1" stop-color="#1A1A1F"/></linearGradient>
<radialGradient id="{p}pupil" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#6B3B26"/><stop offset="1" stop-color="#2A140C"/></radialGradient>
<filter id="{p}stk" filterUnits="userSpaceOnUse" x="-1500" y="-1500" width="4000" height="4000"><feMorphology in="SourceAlpha" operator="dilate" radius="34" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/>
 <feGaussianBlur in="d" stdDeviation="26"/><feOffset dx="14" dy="30" result="o"/><feFlood flood-color="#3E7A0E" flood-opacity=".45"/><feComposite in2="o" operator="in" result="sh"/>
 <feMerge><feMergeNode in="sh"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
'''
    glows=f'''<radialGradient id="{p}g4" cx="120" cy="960" r="528" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#B6A2FF" stop-opacity="1"/><stop offset=".5" stop-color="#B6A2FF" stop-opacity="0.6"/><stop offset="1" stop-color="#B6A2FF" stop-opacity="0"/></radialGradient><rect width="1024" height="1024" fill="url(#{p}g4)"/>
<radialGradient id="{p}g5" cx="260" cy="150" r="416" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".55"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity="0.25"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient><rect width="1024" height="1024" fill="url(#{p}g5)"/>
<radialGradient id="{p}g6" cx="900" cy="300" r="384" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F4FF7A" stop-opacity=".5"/><stop offset=".5" stop-color="#F4FF7A" stop-opacity="0.23"/><stop offset="1" stop-color="#F4FF7A" stop-opacity="0"/></radialGradient><rect width="1024" height="1024" fill="url(#{p}g6)"/>'''
    inner=f'''
<g filter="url(#{p}stk)">
 <path d="M640 640 L790 790" stroke="url(#{p}hand)" stroke-width="120" stroke-linecap="round"/>
 <circle cx="450" cy="450" r="268" fill="url(#{p}ring)"/>
</g>
<path d="M670 670 L770 770" stroke="#fff" stroke-opacity=".22" stroke-width="22" stroke-linecap="round" filter="url(#{p}b6)"/>
<circle cx="450" cy="450" r="268" fill="url(#{p}ring)" filter="url(#{p}vol)"/>
<circle cx="450" cy="450" r="218" fill="url(#{p}glassg)"/>
<!-- face -->
<g>
 <circle cx="370" cy="470" r="74" fill="#fff" filter="url(#{p}vol)"/>
 <circle cx="548" cy="470" r="74" fill="#fff" filter="url(#{p}vol)"/>
 <circle cx="390" cy="486" r="44" fill="url(#{p}pupil)"/><circle cx="568" cy="486" r="44" fill="url(#{p}pupil)"/>
 <circle cx="404" cy="468" r="15" fill="#fff"/><circle cx="582" cy="468" r="15" fill="#fff"/>
 <circle cx="378" cy="506" r="6" fill="#fff" opacity=".8"/><circle cx="556" cy="506" r="6" fill="#fff" opacity=".8"/>
 <path d="M438 590 Q462 612 486 590" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/>
 <ellipse cx="300" cy="575" rx="30" ry="16" fill="#FF7FA8" opacity=".55" filter="url(#{p}b6)"/>
 <ellipse cx="620" cy="575" rx="30" ry="16" fill="#FF7FA8" opacity=".55" filter="url(#{p}b6)"/>
</g>
<!-- glass highlight -->
<path d="M282 380 C300 300 360 254 430 244" fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round" opacity=".55" filter="url(#{p}b6)"/>
<circle cx="300" cy="440" r="12" fill="#fff" opacity=".5"/>
'''
    return tile(p,[(0,'#E4FF9C'),(.5,'#B9F562'),(1,'#8FE53A')],glows,inner,d)

# ---------- D · white · frosted flask ----------
def flask(p):
    d=defs_common(p,'#7C879A',shade_col='#6B7690',shade_op=.35,hl_op=.95,vs=22,vd=16)
    d+=f'''
<linearGradient id="{p}liq" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#0FB39A"/><stop offset=".35" stop-color="#7FD03A"/><stop offset=".6" stop-color="#FFC22E"/><stop offset=".8" stop-color="#FF8A3D"/><stop offset="1" stop-color="#FF3E86"/></linearGradient>
<linearGradient id="{p}cork" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A8294"/><stop offset="1" stop-color="#4C5363"/></linearGradient>
<linearGradient id="{p}gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity=".25"/></linearGradient>
<linearGradient id="{p}gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE07A"/><stop offset="1" stop-color="#FFA21F"/></linearGradient>
<clipPath id="{p}fc"><path id="{p}fp" d="M430 210 H594 V370 C720 410 800 520 800 640 C800 800 670 880 512 880 C354 880 224 800 224 640 C224 520 304 410 430 370Z"/></clipPath>
'''
    F='M430 210 H594 V370 C720 410 800 520 800 640 C800 800 670 880 512 880 C354 880 224 800 224 640 C224 520 304 410 430 370Z'
    glows=f'''<radialGradient id="{p}g7" cx="200" cy="140" r="480" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".5" stop-color="#fff" stop-opacity="0.41"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><rect width="1024" height="1024" fill="url(#{p}g7)"/>
<radialGradient id="{p}g8" cx="880" cy="940" r="448" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#D6DCE6" stop-opacity=".8"/><stop offset=".5" stop-color="#D6DCE6" stop-opacity="0.36"/><stop offset="1" stop-color="#D6DCE6" stop-opacity="0"/></radialGradient><rect width="1024" height="1024" fill="url(#{p}g8)"/>'''
    inner=f'''
<ellipse cx="530" cy="900" rx="300" ry="46" fill="#7C879A" opacity=".35" filter="url(#{p}b14)"/>
<g filter="url(#{p}drop)"><path d="{F}" fill="#EEF2F7"/></g>
<g clip-path="url(#{p}fc)">
 <g filter="url(#{p}b6)">
 <path d="M200 560 C320 520 420 600 520 560 C620 520 720 580 840 540 V900 H200Z" fill="url(#{p}liq)"/>
 <circle cx="430" cy="730" r="30" fill="#fff" opacity=".7"/><circle cx="580" cy="680" r="18" fill="#fff" opacity=".7"/><circle cx="640" cy="780" r="36" fill="#fff" opacity=".55"/>
 </g>
</g>
<!-- frosted glass over liquid -->
<path d="{F}" fill="url(#{p}gl)" opacity=".35"/>
<path d="{F}" fill="none" stroke="#C3CCD9" stroke-width="10"/><path d="{F}" fill="none" stroke="#fff" stroke-width="5" opacity=".9" transform="translate(-4 -4)"/>
<path d="M300 560 C320 480 380 430 440 410" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round" opacity=".85" filter="url(#{p}b6)"/>
<!-- cork -->
<rect x="404" y="160" width="216" height="96" rx="44" fill="url(#{p}cork)"/><rect x="430" y="176" width="110" height="20" rx="10" fill="#fff" opacity=".35"/>
<!-- AI sparkles popping out -->
<g filter="url(#{p}drop)"><path d="{star(752,260,96)}" fill="url(#{p}gold)"/></g><ellipse cx="730" cy="225" rx="10" ry="22" fill="#fff" opacity=".8" transform="rotate(30 730 225)"/>
<path d="{star(850,420,42)}" fill="url(#{p}gold)"/>
<circle cx="268" cy="300" r="40" fill="#8DB4FF" filter="url(#{p}vol)"/>
'''
    return tile(p,[(0,'#FFFFFF'),(1,'#E3E8EF')],glows,inner,d,rimc='#fff',rimop=1)

ICONS=[('a','试纸',strip),('b','发光帖子',bubble),('c','侦探放大镜',lens),('d','浓度烧瓶',flask)]
