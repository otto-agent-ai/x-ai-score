# Four iOS-style glass icons, 1024 viewBox. Each fn(p) takes an id prefix.
SQ = 'M512 0C860 0 1024 164 1024 512S860 1024 512 1024 0 860 0 512 164 0 512 0Z'
def squircle_path(pad=0):
    # superellipse-like rounded rect
    s=1024-2*pad; r=0.225*1024
    return f'<rect x="{pad}" y="{pad}" width="{s}" height="{s}" rx="{r}"/>'

def frame(p, bg_stops, inner, glow='#ffffff', dark=False):
    stops=''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in bg_stops)
    rim = '#ffffff' if not dark else '#8a8a92'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">
<defs>
<linearGradient id="{p}bg" x1="0.15" y1="0" x2="0.85" y2="1">{stops}</linearGradient>
<linearGradient id="{p}rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{rim}" stop-opacity=".9"/><stop offset=".45" stop-color="{rim}" stop-opacity=".15"/><stop offset="1" stop-color="{rim}" stop-opacity=".55"/></linearGradient>
<radialGradient id="{p}sheen" cx=".3" cy=".12" r=".7"><stop offset="0" stop-color="#fff" stop-opacity="{.10 if dark else .45}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<filter id="{p}sh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="22"/><feOffset dy="26"/><feComponentTransfer><feFuncA type="linear" slope=".28"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="{p}soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="{p}blur8"><feGaussianBlur stdDeviation="8"/></filter>
<clipPath id="{p}clip"><rect x="0" y="0" width="1024" height="1024" rx="230"/></clipPath>
</defs>
<g clip-path="url(#{p}clip)">
<rect width="1024" height="1024" fill="url(#{p}bg)"/>
<rect width="1024" height="1024" fill="url(#{p}sheen)"/>
{inner}
</g>
<rect x="6" y="6" width="1012" height="1012" rx="225" fill="none" stroke="url(#{p}rim)" stroke-width="12"/>
</svg>'''

def strip(p):
    # A: blue · frosted test strip with 5 pads
    cols=['#14A395','#86BF3C','#F2BE1A','#F5891F','#E0245E']
    pads=''.join(f'<rect x="-92" y="{-150+i*92}" width="184" height="72" rx="22" fill="{c}"/>' for i,c in enumerate(cols))
    padshine=''.join(f'<rect x="-80" y="{-144+i*92}" width="120" height="14" rx="8" fill="#fff" opacity=".45"/>' for i in range(5))
    inner=f'''
<defs>
<linearGradient id="{p}glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity=".28"/></linearGradient>
<linearGradient id="{p}card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#E9F4FF"/></linearGradient>
</defs>
<!-- long diagonal light band like reference -->
<path d="M180 1024 L1024 180 L1024 520 L520 1024Z" fill="#fff" opacity=".12"/>
<!-- back glass card -->
<g transform="translate(600 470) rotate(24)" filter="url(#{p}sh)">
  <rect x="-170" y="-250" width="340" height="470" rx="64" fill="url(#{p}glass)" stroke="#fff" stroke-opacity=".9" stroke-width="10"/>
  <rect x="-110" y="-180" width="200" height="26" rx="13" fill="#fff" opacity=".85"/>
  <rect x="-110" y="-124" width="140" height="26" rx="13" fill="#fff" opacity=".65"/>
  <rect x="-110" y="-68" width="170" height="26" rx="13" fill="#fff" opacity=".65"/>
</g>
<!-- front test strip -->
<g transform="translate(420 540) rotate(-18)" filter="url(#{p}sh)">
  <rect x="-130" y="-330" width="260" height="660" rx="70" fill="url(#{p}card)"/>
  <rect x="-130" y="-330" width="260" height="660" rx="70" fill="none" stroke="#fff" stroke-width="8"/>
  <g transform="translate(0 -230)">
    <circle cx="0" cy="0" r="46" fill="#1D9BF0" opacity=".14"/>
    <path d="M0 -34 C6 -8 8 -6 34 0 C8 6 6 8 0 34 C-6 8 -8 6 -34 0 C-8 -6 -6 -8 0 -34Z" fill="#1D9BF0"/>
  </g>
  {pads}{padshine}
</g>
<!-- sparkle -->
<path d="M800 210 C808 250 814 256 854 264 C814 272 808 278 800 318 C792 278 786 272 746 264 C786 256 792 250 800 210Z" fill="#fff"/>
<circle cx="230" cy="250" r="14" fill="#fff" opacity=".7"/>
'''
    return frame(p,[(0,'#1A9BFF'),(1,'#86CCFF')],inner)

def bubble(p):
    # B: dark · iridescent glass post bubble with AI sparkle + eyes
    inner=f'''
<defs>
<linearGradient id="{p}iri" x1="0.1" y1="0.05" x2="0.85" y2="1"><stop offset="0" stop-color="#66B6FF"/><stop offset=".38" stop-color="#8B7BFF"/><stop offset=".68" stop-color="#E79BD8"/><stop offset="1" stop-color="#FFC9A3"/></linearGradient>
<radialGradient id="{p}hl" cx=".3" cy=".22" r=".55"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="{p}glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFD8C4" stop-opacity=".75"/><stop offset="1" stop-color="#FFD8C4" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="520" cy="760" rx="300" ry="90" fill="url(#{p}glow)"/>
<path id="{p}b" d="M300 230 H724 C800 230 846 276 846 352 V600 C846 676 800 722 724 722 H520 L400 812 C388 821 372 812 374 797 L386 722 H300 C224 722 178 676 178 600 V352 C178 276 224 230 300 230Z" fill="url(#{p}iri)"/>
<path d="M300 230 H724 C800 230 846 276 846 352 V600 C846 676 800 722 724 722 H520 L400 812 C388 821 372 812 374 797 L386 722 H300 C224 722 178 676 178 600 V352 C178 276 224 230 300 230Z" fill="url(#{p}hl)"/>
<path d="M300 236 H724 C796 236 840 280 840 352" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="10" stroke-linecap="round"/>
<!-- eyes -->
<ellipse cx="420" cy="470" rx="40" ry="56" fill="#fff"/>
<ellipse cx="604" cy="470" rx="40" ry="56" fill="#fff"/>
<circle cx="430" cy="486" r="22" fill="#2A2150"/><circle cx="614" cy="486" r="22" fill="#2A2150"/>
<circle cx="438" cy="476" r="7" fill="#fff"/><circle cx="622" cy="476" r="7" fill="#fff"/>
<path d="M476 592 Q512 622 548 592" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round"/>
<!-- AI sparkle -->
<path d="M760 150 C772 212 782 222 844 234 C782 246 772 256 760 318 C748 256 738 246 676 234 C738 222 748 212 760 150Z" fill="#fff"/>
<path d="M856 330 C861 352 864 355 886 360 C864 365 861 368 856 390 C851 368 848 365 826 360 C848 355 851 352 856 330Z" fill="#fff" opacity=".8"/>
<circle cx="870" cy="880" r="34" fill="#4A4A55"/><circle cx="862" cy="872" r="10" fill="#fff" opacity=".25"/>
'''
    return frame(p,[(0,'#3A3A40'),(1,'#141416')],inner,dark=True)

def lens(p):
    # C: lime · cute magnifier detective with sticker outline
    inner=f'''
<defs>
<radialGradient id="{p}lav" cx=".1" cy=".95" r=".6"><stop offset="0" stop-color="#B9A8FF" stop-opacity=".9"/><stop offset="1" stop-color="#B9A8FF" stop-opacity="0"/></radialGradient>
<linearGradient id="{p}lensg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3B3B44"/><stop offset="1" stop-color="#111114"/></linearGradient>
<linearGradient id="{p}handle" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2A2A30"/><stop offset="1" stop-color="#4A4A54"/></linearGradient>
</defs>
<rect width="1024" height="1024" fill="url(#{p}lav)"/>
<g filter="url(#{p}sh)">
 <!-- sticker outline -->
 <g stroke="#fff" stroke-width="56" stroke-linejoin="round" stroke-linecap="round" fill="#fff">
  <circle cx="450" cy="440" r="250"/>
  <path d="M630 620 L800 790" />
 </g>
 <path d="M630 620 L800 790" stroke="url(#{p}handle)" stroke-width="96" stroke-linecap="round"/>
 <path d="M640 640 L770 770" stroke="#fff" stroke-opacity=".25" stroke-width="14" stroke-linecap="round"/>
 <circle cx="450" cy="440" r="230" fill="url(#{p}lensg)"/>
 <!-- 5-step ring -->
 <g fill="none" stroke-width="22" stroke-linecap="round">
  <path d="M260 440 A190 190 0 0 1 291 335" stroke="#14A395"/>
  <path d="M310 312 A190 190 0 0 1 395 258" stroke="#86BF3C"/>
  <path d="M422 252 A190 190 0 0 1 528 266" stroke="#F2BE1A"/>
  <path d="M554 280 A190 190 0 0 1 620 350" stroke="#F5891F"/>
  <path d="M632 378 A190 190 0 0 1 640 440" stroke="#E0245E"/>
 </g>
 <!-- eyes -->
 <circle cx="380" cy="470" r="62" fill="#fff"/><circle cx="530" cy="470" r="62" fill="#fff"/>
 <circle cx="398" cy="482" r="36" fill="#4A2A1E"/><circle cx="548" cy="482" r="36" fill="#4A2A1E"/>
 <circle cx="410" cy="468" r="12" fill="#fff"/><circle cx="560" cy="468" r="12" fill="#fff"/>
 <path d="M430 580 Q456 602 482 580" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/>
 <!-- glass glint -->
 <path d="M300 330 A180 180 0 0 1 360 280" stroke="#fff" stroke-opacity=".55" stroke-width="20" fill="none" stroke-linecap="round"/>
</g>
'''
    return frame(p,[(0,'#E2FF9A'),(.55,'#B8F55E'),(1,'#93E83A')],inner)

def flask(p):
    # D: white · glass flask with gradient liquid
    inner=f'''
<defs>
<linearGradient id="{p}liq" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#14A395"/><stop offset=".35" stop-color="#86BF3C"/><stop offset=".6" stop-color="#F2BE1A"/><stop offset=".8" stop-color="#F5891F"/><stop offset="1" stop-color="#E0245E"/></linearGradient>
<linearGradient id="{p}glass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".5" stop-color="#E6ECF3" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity=".85"/></linearGradient>
<clipPath id="{p}fc"><path d="M440 250 H584 V430 L760 720 C792 772 756 830 694 830 H330 C268 830 232 772 264 720 L440 430Z"/></clipPath>
</defs>
<ellipse cx="512" cy="860" rx="280" ry="40" fill="#8A94A6" opacity=".25" filter="url(#{p}blur8)"/>
<g filter="url(#{p}sh)">
<path d="M440 250 H584 V430 L760 720 C792 772 756 830 694 830 H330 C268 830 232 772 264 720 L440 430Z" fill="url(#{p}glass)"/>
<g clip-path="url(#{p}fc)">
 <path d="M200 600 C320 560 420 640 520 600 C620 560 720 620 820 590 V900 H200Z" fill="url(#{p}liq)"/>
 <path d="M200 600 C320 560 420 640 520 600 C620 560 720 620 820 590" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="12"/>
 <circle cx="420" cy="720" r="22" fill="#fff" opacity=".6"/><circle cx="560" cy="680" r="14" fill="#fff" opacity=".6"/><circle cx="610" cy="760" r="26" fill="#fff" opacity=".5"/>
</g>
<path d="M440 250 H584 V430 L760 720 C792 772 756 830 694 830 H330 C268 830 232 772 264 720 L440 430Z" fill="none" stroke="#C9D2DE" stroke-width="12" stroke-linejoin="round"/>
<rect x="414" y="218" width="196" height="58" rx="29" fill="#5E6878"/>
<rect x="436" y="230" width="90" height="14" rx="7" fill="#fff" opacity=".35"/>
<path d="M468 300 V440 L330 668" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" opacity=".9"/>
</g>
<!-- AI sparkles rising -->
<path d="M690 200 C700 252 708 260 760 270 C708 280 700 288 690 340 C680 288 672 280 620 270 C672 260 680 252 690 200Z" fill="#F7B733"/>
<path d="M780 330 C785 354 789 358 813 362 C789 366 785 370 780 394 C775 370 771 366 747 362 C771 358 775 354 780 330Z" fill="#FFCC55"/>
<circle cx="330" cy="330" r="30" fill="#7EA8FF" opacity=".75"/><circle cx="300" cy="420" r="16" fill="#B49CFF" opacity=".75"/>
'''
    return frame(p,[(0,'#FFFFFF'),(1,'#E9EDF2')],inner)

ICONS=[('a','试纸',strip),('b','发光帖子',bubble),('c','侦探放大镜',lens),('d','浓度烧瓶',flask)]
