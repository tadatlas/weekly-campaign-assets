# Property Showcase — Awards Edition — 3 Methuen Avenue

Bespoke property marketing EDM for 3 Methuen Avenue, Mosman: 2026 HIA NSW Home of the Year. Open home Saturday 12 December 2026, 12–12:30pm.

**Status:** SENT 10 Dec 2026, ActiveCampaign campaign 807. Closed out. Creative reference in the Property Showcase Library (Life & Local › Custom Features › Property Showcase Library › Awards Edition).

The exact as-sent HTML, subject, preview text, audience and known issues are in [`as-sent/`](as-sent/). It differs from the V1.5 hand-off file below (CTAs changed to "Enquire now" in AC).

| File | What it is |
| --- | --- |
| `build_final.py` | Build source. Since the closeout it emits corrected (content-width) mobile buttons, so a rebuild no longer matches the historical HTML here |
| `xhtml_pass.py` | Stripo/XHTML well-formedness pass (last build step) |
| `as-sent/` | **Exact as-sent HTML** from ActiveCampaign (campaign 807) and the send record. Never edit |
| `3-methuen-avenue-awards-edition-SEND.html` | V1.5 hand-off file given to Theo for ActiveCampaign (historical; not what was sent, see `as-sent/`) |
| `3-methuen-avenue-awards-edition.html` | Review proof build, which shows the Life & Local placeholder slot |
| `img/` | Hosted campaign images. The email links to these at a pinned commit, so don't change them |
| `proof/` | Desktop and mobile proofs |

Reusable parts of this email are extracted as components EML-* in the Email component library (`tadatlas/atlasiqmarketing/email/components/`) and the Figma Atlas Real Estate Design System › Email Marketing.
