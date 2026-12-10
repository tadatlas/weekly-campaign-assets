# Property Showcase Library

Bespoke property marketing EDMs, each designed around one property's strengths. These are **creative references, not templates**. A future showcase starts from the property, not from a file here.

Hierarchy: Property Marketing → Property Showcase Library → *edition* → *property*

| Folder | What's in it |
| --- | --- |
| `<edition>/<address>-<monyyyy>/` | One execution: `build_final.py` (edit this, never the HTML), the production HTML, `img/` (hosted campaign images) and `proof/` (approved desktop and mobile proofs) |

Editions so far:

| Edition | Execution | Status |
| --- | --- | --- |
| Awards Edition | `awards-edition/3-methuen-avenue-dec2026/`: 2026 HIA NSW Home of the Year | Pre-send QA, Dec 2026 |

How this relates to `property-spotlight/`: that folder holds loose images for the standard property spotlight emails (e.g. 26 Redan Street). Bespoke showcase executions live here, with their source, so they can be referenced later.

Where everything else lives:
- **Strategy, approvals and performance:** Notion, Atlas OS › Projects & Campaigns
- **Creative and approved visual proofs:** Figma, Atlas Real Estate Design System
- **Final email and send history:** ActiveCampaign

## EDM production standards (apply to every showcase)
- No decorative italics in live EDM copy or headlines. Use Rhymes regular. Approved brand lockups stay unchanged (footer "Real Estate, *Reimagined.*"). Italics are allowed only inside designed campaign artwork.
- No ActiveCampaign system block (Sent to / Unsubscribe / sender info) in the HTML. ActiveCampaign appends it.
- Left-aligned on one grid. No centred blocks.
- Agent cards: uncropped square portraits, name, title, phone and email. No director voice or sign-off unless the brief asks for it.
- Reconfirm inspection details against the live listing during pre-send QA.

Same house rules as the rest of this repo: don't rename, move or delete files an email links to.
