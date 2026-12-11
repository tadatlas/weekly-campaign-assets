"""EDM standards 10 Dec 2026: primary CTA = content-sized Fakt caps, 11px / 500 / 1.68px, padding 16px 32px (44px target), never full width."""
import re, sys
f=sys.argv[1]; s=open(f,encoding="utf-8").read()  # usage: cta_standard.py file.html
m=re.search(r'<a [^>]*class="es-button es-button-7720"[^>]*>', s); a=m.group(0)
b=(a.replace("font-weight: normal","font-weight: 500").replace("letter-spacing: 2px","letter-spacing: 1.68px")
    .replace("padding: 10px 25px","padding: 16px 32px").replace("mso-border-alt: 10px solid #ebe4df","mso-border-alt: 16px solid #ebe4df"))
assert b.count("16px 32px")==1 and "1.68px" in b and "500" in b
s=s.replace(a,b)
n=s.count(".es-module-link a.es-button.es-button-7720{padding:10px 15px !important}")
s=s.replace(".es-module-link a.es-button.es-button-7720{padding:10px 15px !important}",".es-module-link a.es-button.es-button-7720{padding:16px 32px !important}")
s=s.replace("a.es-button.es-button-7720{font-size:11px !important}","a.es-button.es-button-7720{font-size:11px !important;padding:16px 32px !important;display:inline-block !important;width:auto !important}")
assert n<=1
assert 'es-m-fw' not in s.split("<body",1)[1], "a button carries es-m-fw (full width on mobile)"
open(f,"w",encoding="utf-8").write(s); print("CTA fixed")
