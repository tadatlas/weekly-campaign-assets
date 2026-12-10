# Property Showcase Library

Bespoke property marketing EDMs, each designed around one property's strengths. These are **creative references, not templates**. A future showcase starts from the property, not from a file here.

Hierarchy (TD, 10 Dec 2026): Master Brand Platform → Life & Local → Custom Features → Property Showcase Library → *edition* → *property*. Custom Features is a proposed Life & Local offering; inclusions, eligibility and commercials are still to be set.

| Folder | What's in it |
| --- | --- |
| `<edition>/<address>-<monyyyy>/` | One execution: `build_final.py` (edit this, never the HTML), the production HTML, `img/` (hosted campaign images), `proof/` (approved desktop and mobile proofs) and, once sent, `as-sent/` (exact ActiveCampaign HTML and send record, never edited) |

Editions so far:

| Edition | Execution | Status |
| --- | --- | --- |
| Awards Edition | `awards-edition/3-methuen-avenue-dec2026/`: 2026 HIA NSW Home of the Year | Sent 10 Dec 2026 (ActiveCampaign 807). As-sent HTML in `as-sent/` |

How this relates to `property-spotlight/`: that folder holds loose images for the standard property spotlight emails (e.g. 26 Redan Street). Bespoke showcase executions live here, with their source, so they can be referenced later.

Where everything else lives:
- **Strategy, approvals and performance:** Notion, Atlas OS › Projects & Campaigns
- **Creative and approved visual proofs:** Figma, Atlas Real Estate Design System
- **Final email and send history:** ActiveCampaign

## EDM production standards
The permanent standards (buttons, CTAs, typography, inspection details, photography, white space, link QA, preview text) are maintained once, in the Email component library: `tadatlas/atlasiqmarketing` › `email/STANDARDS.md`. Reusable parts of each showcase are recorded there as components; the showcase itself stays bespoke.

Same house rules as the rest of this repo: don't rename, move or delete files an email links to.
