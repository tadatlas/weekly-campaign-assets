"""Property Showcase — Awards Edition — 3 Methuen Avenue · PRODUCTION BUILD (V1.1)

Bespoke property marketing EDM (not a Signature Campaign, not a reusable template).
Hierarchy: Property Marketing > Property Showcase Library > Awards Edition > 3 Methuen Avenue.

EDM production standard: no decorative italics in live EDM copy or headlines (Rhymes regular).
Approved brand lockups stay unchanged (footer "Real Estate, Reimagined."). Italics are allowed only
inside designed campaign artwork (e.g. the Life & Local banner image).

Approved creative direction: Direction B (Home of the Year), refined, approved by Theo 10 Dec 2026.
Composition locked. This file is the table-based, Outlook-safe production build of it.
Status: PRE-SEND QA · not scheduled · do not send or schedule without Theo's approval.

Sources
- Composition: directions/build_b.py (approved).
- Agent cards: Wirra EDM (AC 795), uncropped square portraits (DatoCMS fit=max), name, title, phone, email.
- Footer: approved LNS email footer, as Wirra (AC 795). No ActiveCampaign system block:
  AC appends "Sent to / Unsubscribe / sender info" itself.
- CTAs: Atlas EDM system: Stone filled button (radius 4, 16x32, Fakt 500 11px 1.68px caps, VML roundrect
  for Outlook) and underlined Fakt ghost links.

Inspection reconfirmed against the live listing on 10 Dec 2026: Saturday 12 December, 12:00-12:30pm.

ActiveCampaign: paste into the HTML (code) editor. Leave the Preheader field BLANK (the preview text
lives in this HTML).

Two slots are pending inputs from Theo (see PENDING below). Fill them and rebuild:
  python3 signature-showcase-3-methuen/final/build_final.py
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from xhtml_pass import xhtml_pass  # noqa: E402

SUBJECT = "Mosman | A home worth experiencing"
PREVIEW_IF = "%IF $FIRSTNAME != ''%%FIRSTNAME%, discover the 2026 HIA NSW Home of the Year this Saturday.%ELSE%Discover the 2026 HIA NSW Home of the Year this Saturday.%/IF%"

# ---------------------------------------------------------------- PENDING (from Theo)
# 1. Introductory copy "as supplied": not yet received. Current approved-comp copy stands in.
INTRO_LEAD = "Sculptural curves. Considered spaces.<br />A lifestyle shaped by Balmoral."
INTRO_BODY = "Discover what makes the 2026 HIA NSW Home of the Year so exceptional."
# 2. Life & Local dedicated campaign banner, developed separately: drop in its hosted image URL,
#    pixel size and alt text. Until then the slot renders a marked placeholder.
# Life & Local Editorial Promotion Banner, Direction B "The Scene" (Theo's choice for this send, 10 Dec), v0.2 (edition 01 · 3 Methuen). Reusable brand asset from
# life-local-banner/. Hosted on jsDelivr at a pinned commit (the Netlify host requires sign-in).
LL_BANNER = {
    "src": "https://cdn.jsdelivr.net/gh/tadatlas/weekly-campaign-assets@87658632915d5a02522f648e2110af1373f24db4/life-local/editorial-promotion-banner/01-3-methuen/v0.2/01-3-methuen-b-desktop.png", "w": 1200, "h": 720,
    "src_m": "https://cdn.jsdelivr.net/gh/tadatlas/weekly-campaign-assets@87658632915d5a02522f648e2110af1373f24db4/life-local/editorial-promotion-banner/01-3-methuen/v0.2/01-3-methuen-b-mobile.png", "w_m": 1080, "h_m": 1350,
    "alt": "Life &amp; Local. Beyond the architecture. Bold by Design. Made for Mosman Living. Read the feature.",
}

# ---------------------------------------------------------------- hosting
# Image host for the four campaign images in final/img. LOCAL for proofing; set to the hosted folder
# (ActiveCampaign / Stripo library or the approved Netlify asset deploy) before export.
IMG_HOST = os.environ.get("IMG_HOST", "https://cdn.jsdelivr.net/gh/tadatlas/weekly-campaign-assets@79dc4201681b55c438577fa02cffc99d12e325ba/property-showcase/awards-edition/3-methuen-avenue-dec2026/img")
FDE = "https://6b11ded3bbecb124cceaa0d4--peaceful-beijinho-9de58a.netlify.app/assets/fde-dec26"
FONT_RD = "https://cdn.jsdelivr.net/gh/tadatlas/atlas-app-fonts@c85c84ca0c57cd41552bb8aab06f961503b0d687/rhymes%20woff"
FONT_IQ = "https://atlas-iq-webfonts.netlify.app/fonts"

# ---------------------------------------------------------------- links
UTM = "utm_source=property_showcase_edm&amp;utm_medium=email&amp;utm_campaign=property_showcase_awards_3_methuen_12dec2026&amp;utm_content="
LISTING = "https://www.atlas.com.au/property/3-methuen-avenue-mosman-nsw-1p113733"
def L(content, anchor=""):
    return f"{LISTING}?{UTM}{content}{anchor}"
HIA = "https://hia.com.au/awards-and-events/awards/new-south-wales-awards-program/new-south-wales-award-winners-2026/home-of-the-year/home-of-the-year"
LL_URL = f"https://www.atlas.com.au/article/3-methuen-ave?{UTM}life_local_banner"
HOME = f"https://www.atlas.com.au/?{UTM}logo"

# ---------------------------------------------------------------- type
SANS = "'Fakt','Helvetica Neue',helvetica,arial,sans-serif"
DISP = "'Rhymes Display',times,'times new roman',serif"
TEXT = "'Rhymes Text',times,'times new roman',serif"
K = f"font-family:{SANS};font-weight:500;font-size:11px;line-height:16px;letter-spacing:1.68px;text-transform:uppercase;"

def nl(text, color):
    """Plain text that mail clients must not auto-link (dates, times, addresses, phone numbers)."""
    return (f'<span class="x-auto" style="color:{color} !important;text-decoration:none !important;'
            f'border-bottom:0 !important;">{text}</span>')

SAT = "S&#8204;aturday"
DEC = "D&#8204;ecember"
ADDR = "3 Methuen Av&#8204;enue, Mosman"
TIME = "12&#8204;&#8211;12:30&#8204;pm"

def ghost(text, href, color, rule):
    return (f'<a class="m-ghost" href="{href}" target="_blank" style="display:inline-block;{K}color:{color};'
            f'text-decoration:none;border-bottom:1px solid {rule};padding-bottom:4px;">{text}</a>')

def button(text, href, w=230, bg="#1E1E1E", fg="#FFFFFF"):
    return f'''<table role="presentation" cellpadding="0" cellspacing="0" border="0" class="m-btn"><tr><td align="center" bgcolor="{bg}" style="background-color:{bg};border-radius:4px;"><!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" href="{href}" style="height:48px;v-text-anchor:middle;width:{w}px;" arcsize="8%" stroke="f" fillcolor="{bg}"><center style="color:{fg};font-family:helvetica,arial,sans-serif;font-size:11px;letter-spacing:1.68px;">{text.upper()}</center></v:roundrect><![endif]--><!--[if !mso]><!--><a class="m-btna" href="{href}" target="_blank" style="display:inline-block;padding:16px 32px;border-radius:4px;{K}color:{fg};text-decoration:none;">{text}</a><!--<![endif]--></td></tr></table>'''

def bg_block(img, w, h, href, inner, cls):
    """Full-bleed photo with live text over it. Gradient is baked into the image; VML for Outlook."""
    return f'''<tr><td class="{cls}" background="{img}" bgcolor="#1E1E1E" width="680" height="{h}" valign="bottom" style="background-color:#1E1E1E;background-image:url('{img}');background-size:cover;background-position:center;background-repeat:no-repeat;height:{h}px;">
<!--[if gte mso 9]><v:rect xmlns:v="urn:schemas-microsoft-com:vml" fill="true" stroke="false" style="width:680px;height:{h}px;"><v:fill type="frame" src="{img}" color="#1E1E1E" /><v:textbox inset="0,0,0,0"><![endif]-->
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td class="m-gut m-bot" valign="bottom" height="{h}" style="height:{h}px;padding:0 40px 44px 40px;vertical-align:bottom;">{inner}</td></tr></table>
<!--[if gte mso 9]></v:textbox></v:rect><![endif]-->
</td></tr>'''

def fact(label, value, left_rule):
    bl = "border-left:1px solid #DDD6D0;padding-left:20px;" if left_rule else ""
    return (f'<td class="m-stack m-fact{" m-factl" if left_rule else ""}" width="50%" valign="top" style="width:50%;border-top:1px solid #DDD6D0;padding:18px 16px 18px 0;{bl}">'
            f'<div class="m-flabel" style="{K}color:#6C6A68;padding:0 0 6px 0;">{label}</div>'
            f'<div class="m-fval" style="font-family:{TEXT};font-size:21px;line-height:28px;letter-spacing:-0.3px;color:#1E1E1E;">{value}</div></td>')

def agent(img, name, title, tel, tel_disp, email):
    return f'''<td class="m-stack m-pairgap" width="290" valign="top" style="width:290px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
<tr><td style="padding:0 0 18px 0;"><img src="{img}" width="150" height="150" alt="{name}, {title}, Atlas" style="display:block;width:150px;height:150px;border:0;border-radius:4px;" /></td></tr>
<tr><td class="m-signname" align="left" style="font-family:{TEXT};font-size:22px;line-height:28px;letter-spacing:-0.22px;color:#1E1E1E;padding:0 0 4px 0;">{name}</td></tr>
<tr><td align="left" style="{K}color:#1E1E1E;padding:0 0 10px 0;">{title}</td></tr>
<tr><td class="m-body" align="left" style="font-family:{SANS};font-size:14px;line-height:22px;letter-spacing:0.14px;color:#1E1E1E;"><a href="tel:{tel}" style="color:#1E1E1E;text-decoration:none;">{nl(tel_disp, "#1E1E1E")}</a></td></tr>
<tr><td align="left" style="font-family:{SANS};font-size:12px;line-height:20px;color:#1E1E1E;"><a href="mailto:{email}?subject=3%20Methuen%20Avenue%2C%20Mosman" style="color:#1E1E1E;text-decoration:none;">{email}</a></td></tr>
</table></td>'''

PORTRAIT = "https://www.datocms-assets.com/190151/{}?fm=jpg&amp;w=300&amp;h=300&amp;fit=max&amp;q=80"

# ---------------------------------------------------------------- sections
hero_inner = f'''<div style="{K}color:#FFFFFF;padding:0 0 16px 0;">{nl(ADDR, "#FFFFFF")}</div>
<h1 class="m-h1" style="margin:0;font-family:{DISP};font-weight:400;font-size:58px;line-height:62px;letter-spacing:-1.2px;color:#FFFFFF;">Step Inside the<br />Home of the Year.</h1>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin-top:24px;"><tr><td width="64" height="1" style="width:64px;height:1px;font-size:0;line-height:0;background-color:#BFBFBF;padding:0;">&#160;</td></tr></table>
<div style="{K}font-size:12px;color:#FFFFFF;padding:18px 0 0 0;">Open {nl(f"{SAT} 12 {DEC} &#183; {TIME}", "#FFFFFF")}</div>'''

HERO = f'''<tr><td class="m-gut m-cover" bgcolor="#1E1E1E" style="background-color:#1E1E1E;padding:28px 40px 24px 40px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>
<td class="m-logo" align="left" valign="middle" width="153" style="width:153px;"><a href="{HOME}" target="_blank" style="display:block;text-decoration:none;"><img class="m-hide" src="{FDE}/logo-white.png" width="153" height="30" alt="Atlas" style="display:block;width:153px;height:30px;border:0;" /><!--[if !mso]><!--><img class="m-show" src="{FDE}/globe-white.png" width="32" height="32" alt="Atlas" style="display:none;width:0;max-height:0;overflow:hidden;border:0;" /><!--<![endif]--></a></td>
<td align="right" valign="middle" style="{K}color:#FFFFFF;">Mosman Featured Home</td></tr></table></td></tr>
''' + bg_block(f"{IMG_HOST}/hero.jpg", 680, 700, L("hero"), hero_inner, "m-hero")

INTRO = f'''<tr><td class="m-gut m-y" align="left" style="padding:64px 40px 72px 40px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
<tr><td class="m-quote" align="left" style="font-family:{TEXT};font-size:24px;line-height:33px;letter-spacing:-0.4px;color:#1E1E1E;padding:0 0 16px 0;">{INTRO_LEAD}</td></tr>
<tr><td class="m-body" align="left" style="font-family:{SANS};font-size:15px;line-height:24px;letter-spacing:0.1px;color:#1E1E1E;padding:0 0 40px 0;">{INTRO_BODY.replace("Saturday", nl(SAT, "#1E1E1E"))}</td></tr>
<tr><td align="left" style="{K}color:#1E1E1E;padding:0 0 16px 0;">Open for inspection</td></tr>
<tr><td class="m-insp" align="left" style="font-family:{DISP};font-weight:400;font-size:32px;line-height:38px;letter-spacing:-0.5px;color:#1E1E1E;padding:0;">{nl(f"{SAT} 12 {DEC}", "#1E1E1E")}</td></tr>
<tr><td class="m-insp" align="left" style="font-family:{DISP};font-weight:400;font-size:32px;line-height:38px;letter-spacing:-0.5px;color:#1E1E1E;padding:0 0 18px 0;">{nl(TIME, "#1E1E1E")}</td></tr>
<tr><td class="m-lead" align="left" style="font-family:{TEXT};font-size:19px;line-height:27px;letter-spacing:-0.2px;color:#1E1E1E;padding:0 0 4px 0;">{nl(ADDR, "#1E1E1E")}</td></tr>
<tr><td class="m-body" align="left" style="font-family:{SANS};font-size:15px;line-height:24px;letter-spacing:0.1px;color:#1E1E1E;padding:0;">5 Bed &#183; 4 Bath &#183; 4 Car</td></tr>
<tr><td style="padding:32px 0 0 0;"><table role="presentation" class="m-full" cellpadding="0" cellspacing="0" border="0"><tr>
<td class="m-stack" valign="middle">{button("Book inspection", L("book_inspection_intro"))}</td>
<td class="m-gap" width="28" style="width:28px;font-size:0;line-height:0;">&#160;</td>
<td class="m-stack m-ctalink" valign="middle" style="font-size:0;line-height:0;">{ghost("Explore the property", L("explore_property"), "#1E1E1E", "#A5A5A5")}</td>
</tr></table></td></tr>
</table></td></tr>'''

AWARD = f'''<tr><td bgcolor="#1E1E1E" style="background-color:#1E1E1E;padding:0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>
<td class="m-stack" width="300" valign="top" style="width:300px;padding:0;font-size:0;line-height:0;"><a href="{L("pool")}" target="_blank" style="display:block;"><img class="m-img" src="{IMG_HOST}/pool-portrait.jpg" width="300" height="450" alt="The pool and covered terrace beneath the home's curved white roofline" style="display:block;width:300px;max-width:100%;height:auto;border:0;" /></a></td>
<td class="m-stack m-gut m-awd" valign="middle" align="left" style="padding:40px 40px 40px 40px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
<tr><td align="left" style="{K}color:#EBE4DF;padding:0 0 16px 0;">Winner</td></tr>
<tr><td class="m-h2" align="left" style="font-family:{DISP};font-weight:400;font-size:32px;line-height:38px;letter-spacing:-0.5px;color:#FFFFFF;padding:0 0 14px 0;"><h2 style="margin:0;font:inherit;letter-spacing:inherit;color:#FFFFFF;"><a href="{HIA}" target="_blank" style="color:#FFFFFF;text-decoration:none;">2026 HIA NSW<br />Home of the Year.</a></h2></td></tr>
<tr><td class="m-body" align="left" style="font-family:{SANS};font-size:14px;line-height:22px;color:#CFCAC6;padding:0 0 24px 0;">Designed by EMK Architects. Built by Hammercorp.</td></tr>
<tr><td align="left" valign="top" style="border-top:1px solid #3A3A3A;padding:18px 0 0 0;"><div style="{K}color:#A8A39F;padding:0 0 8px 0;">National Finalist</div><a href="{HIA}" target="_blank" style="display:block;font-family:{TEXT};font-size:17px;line-height:24px;letter-spacing:-0.2px;color:#FFFFFF;text-decoration:none;">2027 HIA Australian Home of the Year</a></td></tr>
<tr><td style="padding:24px 0 0 0;font-size:0;line-height:0;">{ghost("Discover the recognition", HIA, "#FFFFFF", "#8C8C8C")}</td></tr>
</table></td></tr></table></td></tr>
'''
SPACE = '<tr><td class="m-sp" height="64" style="height:64px;font-size:0;line-height:0;">&#160;</td></tr>'
LIVING = SPACE + f'''<tr><td class="m-gut" style="padding:0 40px;font-size:0;line-height:0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>
<td width="260" valign="top" style="width:43.333%;padding:0;font-size:0;line-height:0;"><a href="{L("facade")}" target="_blank" style="display:block;"><img src="{IMG_HOST}/facade-portrait.jpg" width="260" height="390" alt="The street facade: a curved white roof over sandstone walls and the entry path to number 3" style="display:block;width:100%;max-width:260px;height:auto;border:0;" /></a></td>
<td width="40" style="width:6.667%;font-size:0;line-height:0;">&#160;</td>
<td width="300" valign="top" style="width:50%;padding:0;font-size:0;line-height:0;"><a href="{L("living")}" target="_blank" style="display:block;"><img src="{IMG_HOST}/living-crop.jpg" width="300" height="390" alt="The living room: a four-metre ceiling, high windows to the garden and a fireplace set in marble" style="display:block;width:100%;max-width:300px;height:auto;border:0;" /></a></td>
</tr></table></td></tr>''' + SPACE

if LL_BANNER:
    LLB = (f'''<tr><td class="ll-d" style="padding:0;font-size:0;line-height:0;"><a href="{LL_URL}" target="_blank" style="display:block;text-decoration:none;"><img src="{LL_BANNER["src"]}" width="680" height="{round(680 * LL_BANNER["h"] / LL_BANNER["w"])}" alt="{LL_BANNER["alt"]}" style="display:block;width:680px;max-width:100%;height:auto;border:0;" /></a></td></tr>'''
           f'''<!--[if !mso]><!--><tr><td class="ll-m" style="display:none;max-height:0;overflow:hidden;mso-hide:all;padding:0;font-size:0;line-height:0;"><a href="{LL_URL}" target="_blank" style="display:block;text-decoration:none;"><img src="{LL_BANNER["src_m"]}" width="680" height="{round(680 * LL_BANNER["h_m"] / LL_BANNER["w_m"])}" alt="{LL_BANNER["alt"]}" style="display:block;width:100%;height:auto;border:0;" /></a></td></tr><!--<![endif]-->'''
           )
else:
    LLB = f'''<tr><td style="padding:8px 0 0 0;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td align="left" bgcolor="#DDD6D0" height="300" style="background-color:#DDD6D0;height:300px;padding:0 40px;border:2px dashed #9A9895;">
<div style="{K}color:#1E1E1E;padding:0 0 8px 0;">Placeholder &#183; Life &amp; Local campaign banner</div>
<div style="font-family:{SANS};font-size:14px;line-height:22px;color:#1E1E1E;">The dedicated banner is in development. It links to {LL_URL.split("?")[0]}</div></td></tr></table></td></tr>'''

CLOSE = f'''<tr><td class="m-gut m-y" align="left" bgcolor="#734137" style="background-color:#734137;padding:88px 40px 80px 40px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
<tr><td style="padding:0 0 32px 0;"><img src="{FDE}/globe-white.png" width="40" height="40" alt="" style="display:block;width:40px;height:40px;border:0;" /></td></tr>
<tr><td align="left" style="{K}color:#EBE4DF;padding:0 0 16px 0;">{nl(ADDR, "#EBE4DF")}</td></tr>
<tr><td class="m-h2" align="left" style="font-family:{DISP};font-weight:400;font-size:40px;line-height:46px;letter-spacing:-0.6px;color:#FFFFFF;padding:0 0 20px 0;"><h2 style="margin:0;font:inherit;letter-spacing:inherit;color:#FFFFFF;">See It for Yourself.</h2></td></tr>
<tr><td class="m-lead" align="left" style="font-family:{TEXT};font-size:21px;line-height:28px;letter-spacing:-0.3px;color:#FFFFFF;padding:0 0 32px 0;">{nl(f"{SAT} 12 {DEC}, {TIME}", "#FFFFFF")}</td></tr>
<tr><td style="padding:0;">{button("Book inspection", L("book_inspection_close"), bg="#FFFFFF", fg="#1E1E1E")}</td></tr>
</table></td></tr>'''

AGENTS = f'''<tr><td class="m-gut m-y" align="left" style="padding:64px 40px 64px 40px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>
{agent(PORTRAIT.format("1774514754-priscilla-ouvrier-atlas-website-agent-image.webp"), "Priscilla Ouvrier", "Sales Agent", "+61404350350", "0404 350 350", "priscillaouvrier@atlas.com.au")}
<td class="m-gap" width="20" style="width:20px;font-size:0;line-height:0;">&#160;</td>
{agent(PORTRAIT.format("1781668714-atlas-website-agent-image-template.jpg"), "Michael Coombs", "Founding Director", "+61424391255", "0424 391 255", "michaelcoombs@atlas.com.au")}
</tr></table></td></tr>'''

OFFICE_MAP = "https://www.google.com/maps/search/?api=1&amp;query=1%2F203+Military+Road+Neutral+Bay+NSW+2089"
FOOTER = f'''<tr><td class="m-gut m-foot" align="left" bgcolor="#1E1E1E" style="background-color:#1E1E1E;padding:56px 40px 48px 40px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td style="padding:0 0 14px 0;"><img src="{FDE}/logo-white.png" width="143" height="28" alt="Atlas" style="display:block;width:143px;height:28px;border:0;" /></td></tr><tr><td align="left" style="font-family:{TEXT};font-size:16px;line-height:24px;color:#EBE4DF;padding:0 0 36px 0;">Real Estate, <i style="font-style:italic;">Reimagined.</i></td></tr></table><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td valign="top"><div style="font-family:{TEXT};font-size:16px;line-height:24px;color:#B8B3AF;padding:0 0 4px 0;">Lower North Shore</div><div class="unstyle-auto-detected-links" style="font-family:{SANS};font-size:11px;line-height:16px;color:#B8B3AF;"><a class="x-auto" href="{OFFICE_MAP}" target="_blank" style="color:#B8B3AF !important;text-decoration:none !important;border-bottom:0 !important;">{nl("1/203 Military R&#8204;oad<br />Neutral Bay NSW 20&#8204;89", "#B8B3AF")}</a></div></td></tr></table><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td align="left" style="font-family:{SANS};font-size:11px;line-height:16px;color:#858281;padding:36px 0 4px 0;"><a href="https://www.atlas.com.au/privacy-policy" target="_blank" style="color:#858281;text-decoration:underline;">Privacy policy</a></td></tr><tr><td align="left" style="font-family:{SANS};font-size:11px;line-height:16px;color:#858281;padding:0 0 4px 0;">&#169; 2026 Atlas IP Pty Ltd</td></tr></table></td></tr>'''

HEAD = f'''<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office" lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta http-equiv="X-UA-Compatible" content="IE=edge" />
<meta name="x-apple-disable-message-reformatting" />
<meta name="format-detection" content="telephone=no, date=no, address=no, email=no, url=no" />
<meta name="color-scheme" content="light" />
<meta name="supported-color-schemes" content="light" />
<title>{SUBJECT}</title>
<!--============================================================================
PROPERTY SHOWCASE — AWARDS EDITION — 3 METHUEN AVENUE | V1.1 production build. Bespoke property marketing EDM.
No decorative italics in live copy (EDM production standard); brand lockups unchanged.
Built by signature-showcase-3-methuen/final/build_final.py. Edit that file, never this HTML.
Subject: {SUBJECT}
Preview: %FIRSTNAME%, discover the 2026 HIA NSW Home of the Year this Saturday.
Leave ActiveCampaign's Preheader field BLANK. Paste into AC's HTML (code) editor.
ActiveCampaign appends Sent to / Unsubscribe / sender info itself: nothing of it belongs in this file.
Do not send or schedule without Theo's approval.
============================================================================-->
<!--[if mso]><style type="text/css">h1,h2,td,div,span,a{{font-family:Times,'Times New Roman',serif;}} .f-sans{{font-family:Helvetica,Arial,sans-serif !important;}}</style><![endif]-->
<style type="text/css">
  @font-face{{font-family:'Rhymes Display';src:url('{FONT_RD}/Rhymes%20Display%20Regular.woff2') format('woff2');font-weight:400;font-style:normal;}}
  @font-face{{font-family:'Rhymes Text';src:url('{FONT_IQ}/rhymes-text-regular.woff2') format('woff2');font-weight:400;font-style:normal;}}
  @font-face{{font-family:'Fakt';src:url('{FONT_IQ}/fakt-normal.woff2') format('woff2');font-weight:400;font-style:normal;}}
  @font-face{{font-family:'Fakt';src:url('{FONT_IQ}/fakt-medium.woff2') format('woff2');font-weight:500;font-style:normal;}}
  html,body{{margin:0 !important;padding:0 !important;height:100% !important;width:100% !important;}}
  *{{-ms-text-size-adjust:100%;-webkit-text-size-adjust:100%;}}
  table,td{{mso-table-lspace:0pt !important;mso-table-rspace:0pt !important;border-collapse:collapse !important;}}
  img{{-ms-interpolation-mode:bicubic;border:0;height:auto;line-height:100%;outline:none;text-decoration:none;display:block;}}
  a{{text-decoration:none;}}
  a[x-apple-data-detectors],.unstyle-auto-detected-links a,.aBn{{color:inherit !important;text-decoration:none !important;font-size:inherit !important;font-family:inherit !important;font-weight:inherit !important;line-height:inherit !important;border-bottom:0 !important;}}
  u + #body a{{color:inherit;text-decoration:none;font-size:inherit;font-family:inherit;font-weight:inherit;line-height:inherit;}}
  .x-auto, .x-auto a, a.x-auto{{text-decoration:none !important;border-bottom:0 !important;}}
  @media only screen and (max-width:700px){{
    .m-full{{width:100% !important;max-width:100% !important;}}
    .m-gut{{padding-left:20px !important;padding-right:20px !important;}}
    .m-y{{padding-top:56px !important;padding-bottom:56px !important;}}
    .m-cover{{padding-top:20px !important;padding-bottom:18px !important;}}
    .m-foot{{padding-top:44px !important;padding-bottom:40px !important;}}
    .m-hero{{height:600px !important;}}
    .m-pool{{height:420px !important;}}
    .m-bot{{padding-bottom:28px !important;height:auto !important;}}
    .m-h1{{font-size:42px !important;line-height:46px !important;letter-spacing:-0.8px !important;}}
    .m-h2{{font-size:32px !important;line-height:38px !important;letter-spacing:-0.4px !important;}}
    .m-quote{{font-size:22px !important;line-height:30px !important;}}
    .m-lead{{font-size:19px !important;line-height:26px !important;}}
    .m-body{{font-size:16px !important;line-height:26px !important;}}
    .m-signname{{font-size:20px !important;line-height:26px !important;}}
    .m-stack{{display:block !important;width:100% !important;max-width:100% !important;}}
    .m-fact{{padding:14px 0 !important;border-left:0 !important;}}
    .m-flabel{{display:inline-block !important;width:84px !important;padding:0 !important;vertical-align:baseline !important;}}
    .m-fval{{display:inline !important;font-size:19px !important;line-height:25px !important;}}
    .m-gap{{display:none !important;width:0 !important;height:0 !important;font-size:0 !important;line-height:0 !important;}}
    .m-pairgap{{padding-bottom:36px !important;}}
    .m-ctalink{{padding-top:24px !important;}}
    .m-img{{width:100% !important;max-width:100% !important;height:auto !important;}}
    .m-hide{{display:none !important;}}
    .m-logo{{width:32px !important;}}
    .m-show{{display:block !important;width:32px !important;height:32px !important;max-height:32px !important;}}
    .ll-d{{display:none !important;max-height:0 !important;overflow:hidden !important;}}
    .ll-m{{display:block !important;max-height:none !important;overflow:visible !important;}}
    .m-sp{{height:40px !important;}}
    .m-awd{{padding-top:40px !important;padding-bottom:48px !important;box-sizing:border-box !important;}}
    .m-insp{{font-size:28px !important;line-height:34px !important;}}
    .m-btn{{width:100% !important;}}
    .m-btna{{display:block !important;padding:16px 12px !important;text-align:center !important;}}
  }}
</style>
</head>
<body id="body" style="margin:0;padding:0;background-color:#F6F6F6;">
<div style="display:none;font-size:1px;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;font-family:helvetica,arial,sans-serif;color:#F6F6F6;">{PREVIEW_IF}
&#8199;&#65279;&#847; &#8199;&#65279;&#847; &#8199;&#65279;&#847; &#8199;&#65279;&#847; &#8199;&#65279;&#847; &#8199;&#65279;&#847; &#8199;&#65279;&#847; &#8199;&#65279;&#847;</div>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background-color:#F6F6F6;">
<tr><td align="center" style="padding:0;">
<!--[if mso]><table role="presentation" width="680" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" cellpadding="0" cellspacing="0" border="0" class="m-full" width="680" style="width:680px;max-width:680px;background-color:#FFFFFF;">
'''
TAIL = '''
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
'''

html = HEAD + HERO + INTRO + AWARD + LIVING + LLB + CLOSE + AGENTS + FOOTER + TAIL
html = xhtml_pass(html)
for bad in ("%SENDER-INFO-SINGLELINE%", "Sent to: %EMAIL%", "%UNSUBSCRIBELINK%"):
    assert bad not in html, bad
out = os.path.join(HERE, "3-methuen-avenue-awards-edition.html")
open(out, "w").write(html)
print("wrote", out, f"{len(html.encode()) / 1024:.1f} KB", "| LL banner:", "SET" if LL_BANNER else "PLACEHOLDER")

# SEND file: what goes into the ActiveCampaign code editor. The dashed review placeholder
# must never be sent, so without a supplied banner the Life & Local slot is left out entirely.
send = html if LL_BANNER else xhtml_pass(HEAD + HERO + INTRO + AWARD + LIVING + CLOSE + AGENTS + FOOTER + TAIL)
assert "Placeholder" not in send and "dashed" not in send
send_out = os.path.join(HERE, "3-methuen-avenue-awards-edition-SEND.html")
open(send_out, "w").write(send)
print("wrote", send_out, f"{len(send.encode()) / 1024:.1f} KB", "| LL banner:", "INCLUDED" if LL_BANNER else "OMITTED (not yet supplied)")
