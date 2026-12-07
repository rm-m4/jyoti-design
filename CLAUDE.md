# CLAUDE.md

GoldenPi design repo. Standalone HTML mockups that open in a browser, with no build, no framework and no package manager. Designs are iterated with Jyoti and Raman, and each change is checked against screenshots they share.

## Start every session here
1. Read `README.md`. It is the project's memory: which file is latest for each workstream, decisions taken, rejected options, design tokens, Figma links and node IDs, and open items.
2. If the task touches the profile, also read `designs/profile-v2/README.md`. For any phone-view change, read `designs/profile-v2/MOBILE-UI-REFERENCE.md` too.
3. Open only the design file the task is about. The profile-v2 files are large (desktop ~170 KB, mobile ~260 KB), so search them for the right section and make targeted edits rather than reading the whole file.

## Layout
- `designs/` holds the deliverables. Edit these.
- `references/source-html/` holds original files that were handed over. Read-only, never edit.
- `references/screenshots/` holds screenshots shared in review, numbered in the order shared. Sub-folders exist per workstream (`profile-v2/`, `riskometer/`). Add new screenshots with the next number.
- `renders/` holds PNGs of designs, made during the work.

## Which file is latest
| Workstream | File |
|---|---|
| Profile (desktop) | `designs/profile-v2/profile-desktop.html` |
| Profile (mobile web) | `designs/profile-v2/profile-mobile.html` |
| Credit Risk-o-Meter | `designs/credit-risk-o-meter.html` |
| Sell Anytime | `designs/goldenpi-sell-anytime.html` |
| Orders DDPI CTA | `designs/orders-ddpi.html` |
| Reports & documents | `designs/reports-documents-figma.html` |

Older or rejected files are kept for the record, and `README.md` says which those are. Don't build on them unless asked.

## Working rules
- Phone-view requests change only the mobile file. Desktop requests change only the desktop file.
- Don't create or change anything in Figma unless asked.
- Share HTML files (as downloads or artifacts), not PNG screenshots. Don't run UI tests unless asked.
- Never add new dividers. Only recolour the ones that already exist.
- Use semibold (600), not bold. Inter is the font, and Satoshi (with an Inter fallback) is used only in `goldenpi-profile.html`. The mobile profile embeds Inter so it works offline. Keep it that way.
- Reuse the tokens listed in `README.md` and the profile-v2 docs. Don't invent new colours, radii or type sizes.
- Keep a file's current behaviour (scenario switchers, preview buttons, `?page=` params) when editing it.

## After each change
- Update the matching README (`README.md` or `designs/profile-v2/README.md`). Record what changed, any new decision or rejected option, and what is still open. This is how the next session picks up the work, so don't skip it.
- If the user gives a new rule, add it to the working rules above as well.
- Commit with a clear message and push. The container is temporary, so work that isn't pushed is lost.
