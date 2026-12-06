import sys,re; sys.path.insert(0,'.')
from icons3 import strip
def noemboss(p, shadow=True):
    s=strip(p)
    s=s.replace(f' filter="url(#{p}vol)"','')           # inner highlight / inner shadow
    s=re.sub(r'<rect x="10" y="10"[^>]*/>\s*<rect x="4" y="4"[^>]*/>','',s)  # tile glass rim
    s=re.sub(r'<g clip-path="url\(#'+p+r'sc\)"><path d="M-200 40 C-80 10 60 70 200 30" [^>]*/></g>','',s)  # highlight line on dip
    s=s.replace(f'<rect x="-185" y="-235" width="370" height="470" rx="110" fill="none" stroke="url(#{p}gedge)" stroke-width="14"/>','')  # card bright edge
    if not shadow:
        s=s.replace(f' filter="url(#{p}drop)"','')
        s=re.sub(r'<path d="M330 420[^>]*/>','',s)
    return s
VARIANTS=[('D1','去凸起',lambda p: noemboss(p)),('D2','去凸起+去投影',lambda p: noemboss(p,False))]
