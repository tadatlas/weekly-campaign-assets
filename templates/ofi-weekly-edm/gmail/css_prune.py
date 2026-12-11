"""Prune unused CSS so the email stays under Gmail's ~16 KB <style> limit.

Gmail ignores CSS past roughly 16 KB, so a heavy Stripo template plus extra
blocks loses mobile rules in Gmail only. 14 Nov OFI (worked) = 16,254 bytes;
21 Nov upload = 21,230 bytes (broke in Gmail iOS).

Removes, from every <style> block (including inside @media):
  - selectors whose classes do not appear in the email body
  - the Stripo editor comment
  - rules left with no selectors, and empty @media blocks
Keeps @font-face, id/attribute selectors and element-only selectors.
Usage: python3 css_prune.py in.html out.html
"""
import re
import sys

src, out = sys.argv[1], sys.argv[2]
s = open(src).read()
body = s[s.find('<body'):]
used = set()
for cls in re.findall(r'class="([^"]*)"', body):
    used.update(cls.split())


def selector_ok(sel):
    classes = re.findall(r'\.([a-zA-Z_][\w-]*)', sel)
    return all(c in used for c in classes)


def prune(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out_parts, i = [], 0
    while i < len(css):
        m = re.compile(r'\s*([^{}]+)\{').match(css, i)
        if not m:
            out_parts.append(css[i:])
            break
        head = m.group(1).strip()
        if head.startswith('@media') or head.startswith('@supports'):
            depth, j = 1, m.end()
            while depth and j < len(css):
                depth += {'{': 1, '}': -1}.get(css[j], 0)
                j += 1
            inner = prune(css[m.end():j - 1])
            if inner.strip():
                out_parts.append(head + '{' + inner + '}')
            i = j
            continue
        end = css.find('}', m.end())
        body_decl = css[m.end():end]
        if head.startswith('@'):
            out_parts.append(head + '{' + body_decl + '}')
        else:
            sels = [x.strip() for x in head.split(',') if selector_ok(x.strip())]
            if sels:
                out_parts.append(','.join(sels) + '{' + body_decl + '}')
        i = end + 1
    return ''.join(out_parts)


before = sum(len(b.encode()) for b in re.findall(r'<style[^>]*>(.*?)</style>', s, re.S))
s = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + prune(m.group(2)) + m.group(3), s, flags=re.S)
s = re.sub(r'<style type="text/css">\s*</style>', '', s)
after_blocks = re.findall(r'<style[^>]*>(.*?)</style>', s, re.S)
after = sum(len(b.encode()) for b in after_blocks)
open(out, 'w').write(s)
print('CSS bytes: %d -> %d (%d blocks)' % (before, after, len(after_blocks)))
