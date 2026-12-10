# Property Showcase — Awards Edition — 3 Methuen Avenue

Bespoke property marketing EDM for 3 Methuen Avenue, Mosman: 2026 HIA NSW Home of the Year. Open home Saturday 12 December 2026, 12–12:30pm.

**Status:** final proofs for approval. Not approved, not loaded into ActiveCampaign, not scheduled.

| File | What it is |
| --- | --- |
| `build_final.py` | Source. Edit this, then run `python3 build_final.py`; never hand-edit the HTML |
| `xhtml_pass.py` | Stripo/XHTML well-formedness pass (last build step) |
| `3-methuen-avenue-awards-edition-SEND.html` | **The file to send.** Paste into the ActiveCampaign code editor (leave the Preheader field blank). Never contains the review placeholder; the Life & Local banner is included only once supplied |
| `3-methuen-avenue-awards-edition.html` | Review proof build, which shows the Life & Local placeholder slot |
| `img/` | Hosted campaign images. The email links to these at a pinned commit, so don't change them |
| `proof/` | Desktop and mobile proofs |

Open before send:
- The Life & Local banner slot is a placeholder until the dedicated banner is supplied. Set `LL_BANNER` in `build_final.py`.
- Reconfirm the inspection against the live listing during pre-send QA.
