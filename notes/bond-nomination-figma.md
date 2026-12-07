# Bond nomination → Figma: context and progress

Status as of 7 Dec 2026. Paused while waiting for a go-ahead on the mobile screens.

## Source
- `designs/bond-nomination.html`: the standalone Bond nomination prototype. It's a single file with inline CSS and JS, and its nav/logo images point to `assets/`, which isn't in this repo.
- The flow is Empty → Add nominees (up to 3, must total 100%, guardian fields for minors) → Review → Nomination form viewer (3 pages, Download PDF = print) → OTP (6 digits, 10:00 timer, resend after 30s) → Success ("submitted to CDSL") → Nominee list.
- Breakpoints:
  - Desktop has a 1200px body: a 360px sidebar, 30px gap and the content card.
  - At 860px and below: one card, a back-arrow header, flat sections split by dividers, and a fixed bottom action bar.
  - The nav switches to the mobile bar below 1000px.
- Reference renders from Playwright, using test data Priya Sharma (Spouse, 60%) and Aarav Sharma (Son, minor, 40%, guardian Priya Sharma / Mother), are in `renders/bond-nomination/`:
  - `d-*.png`: desktop at 1440 wide.
  - `m-*.png`: mobile at 390 wide.
  - The fullPage captures show the sticky bars overlapping content. That's a capture artefact, not part of the design.

## Figma file
- **File:** "Bond Nomination – Flow" in the *GPI - Design Team* drafts. https://www.figma.com/design/sADxB6t2526EarL3FVCZyx
- **Pages:** `🖥 Desktop`, `📱 Mobile`, `🧩 Components`.

### Foundations
- **Variable collection `GoldenPi`** (mode Light):
  - `color/*`: the tokens from the HTML `:root`, plus a few extras (step colours, doc colours, placeholder, overlay).
  - `radius/*`: sm 6, md 8, lg 12, xl 14, 2xl 20, full 999.
  - `space/*`: 2–64.
- **Text styles:** Inter. Groups are Heading, Body, Label, Caption, Micro, Nav, Step, Pill, Doc and Display/OTP, sized to match the HTML CSS.

### Components (`🧩 Components`)
| Component | Variants / props |
|---|---|
| Icon/* (19 + verified, Logo/mark) | From the HTML `<symbol>` SVGs, recolour via stroke |
| Button | Type Primary/Outline × Size Desktop 48 / Mobile 44 / Compact 38; Label, Show icon, Icon (swap) |
| Pill | Tone Neutral/Success/Warning × Size Small/Large; Label |
| Input | Kind Text/Select/Date × State Default/Placeholder/Focus/Error × Size Desktop 48 / Mobile 46; Label, Value, Error message |
| Add nominee button | State Default/Disabled × Size |
| OTP digit | Empty/Focus/Filled |
| Data field | Desktop/Mobile; Label, Value |
| Menu item | Default/Active; Label, Icon |
| Flow step | Done/Active/Upcoming; Number, Title, Description |
| Note | E-sign notice, Text |
| Mobile back header | Title |
| Nav bar | Desktop (1440×69) / Mobile (390×61) |
| Sidebar / Profile | Profile + menu |
| Sidebar / Flow | Step 1–4 (progress 25/50/75/100%) |
| Nominee card | Desktop/Mobile; Initials, Name, Subtitle, Minor, Editable |
| Nominee form | Desktop/Mobile × Minor No/Yes; Initials, Title, Removable |

### Screens built: `🖥 Desktop` (1440, auto layout throughout)
D01 Empty · D02 Add nominees blank · D03 Validation errors · D04 Filled (adult + minor) · D05 Review · D07 OTP (overlay on review) · D08 Success (overlay) · D09 Nominee list.

## Not done yet / known gaps
1. **Mobile screens:** not built. The planned screens are M01 Empty, M02 Add nominees filled, M03 Review, M05 OTP, M06 Success and M07 List, at 390×844 using the Mobile variants above. The build call was rejected in the session, and we're waiting for the user to confirm before retrying.
2. **E-sign document viewer:** not built for desktop (D06) or mobile. It needs the 880×810 modal, the 3 form pages with tables and the bottom consent bar. See `d-5-doc.png` / `m-5-doc.png`.
3. **Real assets:** the logo mark/wordmark, profile photo and portfolio icon are placeholders. They need the files from `assets/` (logo-icon.svg, logo-text.svg, profile-photo.png, portfolio.png, search.svg, bell.svg, nav-glow.png).
4. **Nav paint opacity:** semi-transparent fills were fixed in the components. The nav icon buttons and sidebar dividers rendered solid in the last screenshot, which may have been stale, so they need a visual re-check.
5. **Validation-error inputs** show an empty value. In the HTML the placeholder stays visible.

## Notes for whoever picks this up
- A paint bound to a variable through `setBoundVariableForPaint` drops `opacity`, so set it again on the returned paint (`{...paint, opacity}`).
- `resize()` on an auto-layout frame switches both axes to FIXED. Set `primaryAxisSizingMode='AUTO'` again afterwards. This caused the flow-step text and the modals to collapse.

## Issues spotted in the HTML (not fixed)
- The `COLORS` per-nominee colours are overridden by a `!important` gradient, so all legend dots and bar segments look the same.
- Skip on the Review step throws edits away without asking.
- `age()` returns 99 when there's no DOB.
- `dobText` is copied along when editing saved nominees.
