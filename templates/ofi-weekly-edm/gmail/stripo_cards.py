"""Rebuild OFI cards in the Stripo column structure proven in Gmail.

The ofi-pair design (two cards interleaved row by row, mobile nowrap + ellipsis) breaks in
Gmail iOS whenever a street name does not fit. The 4 Sep 2026 OFI (campaign 612) and the
19 Nov Thursday OFI (campaign 763) render correctly in Gmail; both build each card as its own
block: esdev-mso-table > td.esdev-mso-td.es-m-w50 > table.es-left / table.es-right.
This rewrites every ofi-pair row into that structure, keeping each card's own <p> content
(typography, links, mt-* classes) unchanged, and retargets the mt-* mobile type rules that
were scoped to td.ofi-card.
Usage: python3 stripo_cards.py in.html out.html
"""
import re
import sys

src, out = sys.argv[1], sys.argv[2]
s = open(src).read()

ROW = re.compile(r'<tr>\s*<td align="left" class="(es-m-p25r es-m-p25l es-m-p10t es-m-p(?:25|50)b es-module-\d+)" '
                 r'style="padding: (15px 30px(?: 60px)?); Margin: 0">\s*(<table [^>]*class="ofi-pair".*?</table>)\s*</td>\s*</tr>', re.S)
TBL = 'mso-table-lspace: 0pt; mso-table-rspace: 0pt; border-spacing: 0px'


def cells(pair, side):
    """Return the ordered inner HTML of each cell for one side ('l' or 'r') of an ofi-pair table."""
    out = []
    for m in re.finditer(r'<td\b([^>]*)>(.*?)</td>', pair, re.S):
        attrs, inner = m.group(1), m.group(2)
        if 'ofi-card-gap' in attrs or 'colspan' in attrs:
            continue
        if ('ofi-card-' + side) in attrs:
            cls = re.search(r'class="([^"]*)"', attrs).group(1)
            out.append((cls, inner.strip()))
    return out


def card(parts, width, align, float_):
    """parts: [(class, inner)] in order image, street, suburb, specs, open, time."""
    if not parts or parts[0][1] in ('', '&nbsp;'):
        return ''
    img = parts[0][1]
    rows = ['<tr><td align="center" style="padding: 0; Margin: 0; font-size: 0">%s</td></tr>' % img]
    gaps = [15, 5, 15, 15, 0]          # spacer after image, street, suburb, specs, open
    for (cls, inner), gap in zip(parts[1:], gaps):
        keep = ' '.join(c for c in cls.split() if c.startswith('es-letter-spacing'))
        klass = ('%s es-m-text' % keep).strip()
        if rows and gaps:
            pass
        rows.append('<tr><td align="left" class="%s" style="padding: 0; Margin: 0">%s</td></tr>' % (klass, inner))
    # insert spacers: after image (15), after street (5), after suburb (15), after specs (15)
    sp = '<tr><td align="center" height="%d" style="padding: 0; Margin: 0; font-size: 0"></td></tr>'
    rows = [rows[0], sp % 15, rows[1], sp % 5, rows[2], sp % 15, rows[3], sp % 15] + rows[4:]
    return ('<table align="%s" cellpadding="0" cellspacing="0" class="%s" role="none" style="%s; float: %s">'
            '<tr><td align="left" style="padding: 0; Margin: 0; width: %dpx">'
            '<table cellpadding="0" cellspacing="0" role="presentation" style="%s; width: %dpx">%s</table>'
            '</td></tr></table>') % (align, 'es-left' if align == 'left' else 'es-right', TBL, float_,
                                     width, TBL, width, ''.join(rows))


n = 0
def rebuild(m):
    global n
    n += 1
    rowcls, pad, pair = m.group(1), m.group(2), m.group(3)
    L, R = cells(pair, 'l'), cells(pair, 'r')
    left = card(L, 263, 'left', 'left')
    right = card(R, 262, 'right', 'right')
    return ('<tr><td align="left" class="%s" style="padding: %s; Margin: 0">'
            '<table cellpadding="0" cellspacing="0" class="esdev-mso-table" role="none" style="%s; width: 540px"><tr>'
            '<td valign="top" class="esdev-mso-td es-m-w50" style="padding: 0; Margin: 0">%s</td>'
            '<td class="es-m-w0 es-m-p10r" style="padding: 0; Margin: 0; width: 15px"></td>'
            '<td valign="top" class="esdev-mso-td es-m-w50" style="padding: 0; Margin: 0">%s</td>'
            '</tr></table></td></tr>') % (rowcls, pad, TBL, left, right)


s = ROW.sub(rebuild, s)
assert n > 0, n
assert 'ofi-pair' not in s.split('<body', 1)[1]

# mobile type rules were scoped to td.ofi-card; cards no longer carry that class
#   typography rules carry over; ofi-card layout rules (50% cells, gap, nowrap/ellipsis) are left
#   unmatched and removed by css_prune.py
s = s.replace('.es-content-body td.ofi-card p a.ofi-street', '.es-content-body p a.ofi-street')
s = s.replace('.es-content-body td.ofi-card p.', '.es-content-body p.')
open(out, 'w').write(s)
print('rows rebuilt', n)
