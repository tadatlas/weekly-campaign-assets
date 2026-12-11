"""Minimal phone-fit pass that keeps the proven 14 Nov card structure intact.

Gmail (with CSS) must see the same card markup and card CSS as the 14 Nov OFI,
which rendered correctly: pixel card cells (263 / 15 / 262) driven by the template's
mobile rules. So this pass does NOT touch card cells or any <style> rule. It only:
  - section tables: width 100% + max-width 600, wrapped in MSO-only 600px tables
  - other fixed tables >= 200px (pair tables, Stripo column tables): 100% + max-width
  - card and tile images: width 100% + max-width (HTML width attribute kept)
  - hero tile label/thumb cells: 27% (so the link pair keeps its gap with no CSS)
  - OFF-MARKET headline: white-space normal (recurring nowrap defect)
These let Outlook iOS (no CSS) fit a phone; with CSS, the template's !important
mobile rules override them exactly as in 14 Nov.
Usage: python3 minimal_fluid.py in.html out.html
"""
import re
import sys

src, out = sys.argv[1], sys.argv[2]
s = open(src).read()
TAG = re.compile(r'<(/?)(table)\b([^>]*)>', re.I)


def set_style(attrs, fn):
    m = re.search(r'style="([^"]*)"', attrs)
    if not m:
        return attrs + ' style="%s"' % fn('')
    return attrs[:m.start(1)] + fn(m.group(1)) + attrs[m.end(1):]


def fluid_table(attrs, px):
    attrs = re.sub(r'\swidth="\d+"', ' width="100%"', attrs)
    if ' width="100%"' not in attrs:
        attrs += ' width="100%"'
    def st(css):
        css = re.sub(r'(?<![-\w])width:\s*%dpx;?\s*' % px, '', css).strip()
        css = re.sub(r'max-width:\s*\d+px;?\s*', '', css).strip()
        return ('width: 100%%; max-width: %dpx; ' % px + css).strip()
    return set_style(attrs, st)


pieces, pos, depth, section_depths = [], 0, 0, []
for m in TAG.finditer(s):
    closing, attrs = m.group(1), m.group(3)
    new = m.group(0)
    if not closing:
        depth += 1
        px = re.search(r'(?<![-\w])width:\s*(\d+)px', attrs) or re.search(r'\swidth="(\d+)"', attrs)
        px = int(px.group(1)) if px else 0
        if px >= 200:
            new = '<table' + fluid_table(attrs, px) + '>'
        if re.search(r'class="[^"]*es-(?:header|content|footer)-body', attrs):
            new = ('<!--[if mso]><table role="presentation" width="600" align="center" cellpadding="0" '
                   'cellspacing="0" border="0"><tr><td><![endif]-->' + new)
            section_depths.append(depth)
    else:
        if section_depths and section_depths[-1] == depth:
            new += '<!--[if mso]></td></tr></table><![endif]-->'
            section_depths.pop()
        depth -= 1
    pieces += [s[pos:m.start()], new]
    pos = m.end()
pieces.append(s[pos:])
s = ''.join(pieces)
assert depth == 0 and not section_depths


def fluid_img(m):
    tag = m.group(0)
    w = re.search(r'\swidth="(\d+)"', tag)
    if not w or int(w.group(1)) < 120:
        return tag
    px = int(w.group(1))
    closing = ' />' if tag.endswith('/>') else '>'
    inner = tag[4:-2] if tag.endswith('/>') else tag[4:-1]
    def st(css):
        css = re.sub(r'(?<![-\w])(?:max-)?width:\s*\d+px;?\s*', '', css)
        css = re.sub(r'(?<![-\w])height:\s*\d+px;?\s*', '', css)
        return 'width: 100%%; max-width: %dpx; height: auto; %s' % (px, css.strip())
    return '<img' + set_style(inner, st).rstrip() + closing


s = re.sub(r'<img\b[^>]*class="[^"]*(?:adapt-img|lp2-img)[^"]*"[^>]*/?>', fluid_img, s)

s, n = re.subn(r'<td class="lp2-thumb" width="144" valign="middle" style="width: 144px;',
              '<td class="lp2-thumb" width="27%" valign="middle" style="width: 27%;', s)
assert n >= 1, n
s, n = re.subn(r'<td class="lp2-all-lbl" width="144" height="36" align="left" valign="middle" style="width: 144px;',
              '<td class="lp2-all-lbl" width="27%" height="36" align="left" valign="middle" style="width: 27%;', s)
assert n >= 0, n
s, n = re.subn(r'class="ofi-heading-wrap" style="white-space: nowrap"', 'class="ofi-heading-wrap" style="white-space: normal"', s)
assert n >= 0, n

open(out, 'w').write(s)
print('minimal fluid pass done')
