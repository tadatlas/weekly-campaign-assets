# As sent: ActiveCampaign campaign 807

The exact HTML that went out, kept separate from corrected future-use components. **Never edit this folder.** Corrections live in the Email component library (`tadatlas/atlasiqmarketing` › `email/components/`).

| Field | Value |
| --- | --- |
| ActiveCampaign campaign | 807 · "3 Methuen - Mosman Featured Home" · message 593 |
| Sent | Thursday 10 December 2026, 5:18 pm AEDT (AC `sdate` 2026-12-10T00:18:24-06:00); last send 5:19 pm |
| From | Atlas Headquarters `<no-reply@atlas.com.au>` |
| Subject | `%FIRSTNAME%, step inside Mosman's NSW Home of the Year this Saturday` |
| Preview text (AC Preheader field) | Your invitation to experience the award-winning architecture of 3 Methuen Avenue. |
| Hidden preheader in the HTML (also sent) | `%IF $FIRSTNAME != ''%%FIRSTNAME%, discover the 2026 HIA NSW Home of the Year this Saturday.%ELSE%Discover the 2026 HIA NSW Home of the Year this Saturday.%/IF%` |
| Audience | 42,722 recipients; 42,718 delivered, 4 undeliverable (AC send status). List/segment name: not exposed by the AC connector, confirm in AC |
| UTM campaign | `property_showcase_awards_3_methuen_12dec2026` |

## How this file was captured

Retrieved from the ActiveCampaign API (`campaignMessages`, message 593) on 10 Dec 2026, after send. Byte normalisation only: CRLF line endings written as LF, and invisible or special characters (zero-width non-joiners in dates and addresses, non-breaking spaces, ©, preheader padding) written as numeric entities. Content, markup and URLs are as stored in AC. Tracking redirects (`iq.atlas.com.au/lt.php`) and AC's appended footer (Sent to / Unsubscribe / address) are added per recipient at send and are not in this file.

## Differences from the V1.5 hand-off file (`../3-methuen-avenue-awards-edition-SEND.html`)

1. Both primary CTAs changed in AC from "Book inspection" to **"Enquire now"**, with `utm_content` `enquire_intro` / `enquire_close` (AC shows the original `book_inspection_*` links with 0 clicks).
2. AC's Preheader field was filled in, so two preview texts were sent (see table). The inbox shows AC's.
3. AC's code editor normalised the markup: `<title>` removed, table `width` attributes moved into `style`, self-closing tags opened, duplicate inline font declarations merged. The file is therefore no longer strict XHTML.

## Known issues in the sent version (not to be amended)

- Mobile CSS forces both buttons to full width (`.m-btn{width:100%}`, `.m-btna{display:block}`). Corrected in component EML-BTN-01 and in `../build_final.py`.
- Subject uses `%FIRSTNAME%` with no fallback: contacts without a first name received ", step inside Mosman's…".
- Two preview texts (AC field plus hidden HTML preheader).
- Headlines in Title Case ("Step Inside the Home of the Year.", "See It for Yourself."). Standard is now sentence case.
- Header logo, globe and footer logo are served from a Netlify deploy-preview URL (`6b11ded3…--peaceful-beijinho-9de58a.netlify.app`), which is not a permanent host.
- Michael Coombs' portrait URL is DatoCMS `…atlas-website-agent-image-template.jpg`. The filename suggests a placeholder: confirm it shows his photo.
- "National Finalist, 2027 HIA Australian Home of the Year" links to the 2026 NSW winners page; the national source was unconfirmed at send.

## Performance snapshot (AC, 10 Dec 2026, ~6:30 pm AEDT, first hour)

42,718 delivered · 3,423 unique opens (8.0%; 2,820 verified unique) · 455 unique link clicks · 162 clicking subscribers · 19 unsubscribes · 8 hard / 28 soft bounces. Refresh at 7 days before reporting.
