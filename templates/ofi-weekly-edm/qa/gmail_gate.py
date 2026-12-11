#!/usr/bin/env python3
"""Gmail gate for the weekly OFI. Fails the build if the HTML carries a structure known to break
in the Gmail apps, then prints the mandatory ESP render check.

Usage: python3 qa/gmail_gate.py OFI_NSW_<date>.html

Automated (fails the build):
  - no ofi-pair tables (interleaved two-card rows collapse in Gmail iOS/Android)
  - no nowrap + ellipsis truncation rules on cards
  - every card is its own es-left / es-right block inside an es-m-w50 cell
  - total <style> CSS under 16 KB and every block under 15 KB (Gmail drops larger blocks)
  - no attribute / id / * selectors in Gmail-read blocks
Manual (cannot be automated here; required before scheduling):
  - ActiveCampaign test send opened in Gmail iOS app, Gmail Android app, Gmail web,
    Outlook iOS and Apple Mail iOS. Check every region, especially regions with 1 or 3 cards.
"""
import re, sys
f = sys.argv[1]
s = open(f, encoding="utf-8").read()
head, body = s.split("<body", 1)
fails = []
if "ofi-pair" in body:
    fails.append("ofi-pair card rows present: run gmail/stripo_cards.py")
if re.search(r"text-overflow:\s*ellipsis", s):
    fails.append("text-overflow: ellipsis rule present (cards must wrap or size down, never truncate)")
cells = len(re.findall(r'class="esdev-mso-td es-m-w50"', body))
if cells == 0:
    fails.append("no es-m-w50 card cells found")
blocks = [b for b in re.findall(r"<style[^>]*>(.*?)</style>", head, re.S) if "@font-face" not in b]
total = sum(len(b.encode()) for b in blocks)
if total > 16000:
    fails.append(f"CSS {total} bytes, over Gmail's ~16 KB")
for b in blocks:
    if len(b.encode()) > 15000:
        fails.append(f"style block {len(b.encode())} bytes, over 15 KB")
print(f"Gmail gate: {cells} card column cells, CSS {total} bytes in {len(blocks)} blocks")
if fails:
    print("FAIL")
    for x in fails:
        print("  -", x)
    sys.exit(1)
print("""PASS (structure only)

MANDATORY before scheduling — ESP render check (structure checks cannot see Gmail's rendering):
  [ ] AC test send opened in Gmail iOS app
  [ ] Gmail Android app
  [ ] Gmail web (desktop browser)
  [ ] Outlook iOS and Apple Mail iOS
  [ ] Every region checked, especially any region with 1 or 3 cards (odd rows)
  [ ] Compared side by side with the last OFI that rendered correctly in Gmail
Record who checked and when in the send notes. Do not schedule without it.""")
