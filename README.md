# jyoti-design

GoldenPi designs: the profile area (User details, Bank, Demat, Security, Bond nomination flow, Reports & documents, Logout) and the **Sell Anytime** web flow.

## Open first

| File | What it is |
|---|---|
| `designs/goldenpi-sell-anytime.html` | **Latest Sell Anytime web flow.** Clickable prototype covering Explore, bond detail, portfolio, setup, sell summary, OTP, order placed and My Orders. Live preview: https://claude.ai/artifact/1Y9iFViNx94GSLWpCyjT5Q |
| `designs/reports-documents-figma.html` | **Latest Reports & documents.** Desktop: accordion per report (time period chips, date range, Request report). Phone (<860px): list → bottom sheet with time-period dropdown, file type (Excel / PDF / Word), Download Now. |
| `designs/goldenpi-profile.html` | Whole profile area in one file: User details (no security section), Bank, Demat (DDPI banner + external demat), Security, Reports, Bond nomination flow, Logout dialog. Add `?page=nomination&state=active` to see nominees pre-filled. |
| `designs/bond-nomination.html` | **Standalone Bond nomination prototype** (Inter, `--bg #f7f5f2`, ink `#322811`). Being converted to Figma: https://www.figma.com/design/sADxB6t2526EarL3FVCZyx. Progress and next steps are in `notes/bond-nomination-figma.md`; renders are in `renders/bond-nomination/`. |
| `designs/reports-documents.html` | Older Reports version: radio options + single Request report button. |
| `designs/reports-mobile-playful.html` | Playful mobile exploration (coloured icon tiles). Not chosen. |

## Bond nomination flow (in `goldenpi-profile.html`)
Empty state → Nominee details (up to 3, shares must total 100%, guardian fields appear for minors, Split equally) → Review (allocation bar) → E-sign (6-digit OTP, 10:00 timer, resend) → Success (submitted to CDSL) → Active list (edit, Add another nominee hidden at 3).

## Bond nomination → Figma (`designs/bond-nomination.html`)
- **Figma file:** "Bond Nomination – Flow", GPI - Design Team drafts, file `sADxB6t2526EarL3FVCZyx`.
- **Foundations:** a `GoldenPi` variable collection for colour, radius and space, plus Inter text styles.
- **Components:** Button, Input, Pill, Nav bar, both sidebars, Nominee card/form and the other pieces, with auto layout throughout.
- **Done:** 8 desktop screens (empty, blank, errors, filled, review, OTP, success, list).
- **Next:**
  - Mobile screens (390), which need sign-off first.
  - The e-sign document viewer.
  - Swap the placeholder logo and avatar for the real `assets/` files.
- **Full details:** `notes/bond-nomination-figma.md`.

## Sell Anytime flow (`goldenpi-sell-anytime.html`)
Rebuilt from `references/source-html/sell-anytime/sell-anytime-web-flow-original.html` in the GoldenPi design system, with better UX.
- **Pages:** Explore → Bond detail → Portfolio (Sell button per holding) → Setup (demat → DDPI → transfer, when needed) → Sell summary (price-lock timer) → OTP (6 boxes) → Order placed → My Orders (list + detail panel with tracker).
- **Modals:** How it works, Sell kit, OTP, Done, plus two guide modals.
- **Scenarios:** customer segments A/B/C/D, the 1 PM cut-off, units unavailable, and selling paused. Switch between them in the collapsed prototype-controls panel at the top right.
- **Look:** matches the logged-in Explore page (goldenpi.com/user/explore) and Figma frames 2046:7913 (Collection), 2040:4778 (My Orders), 1893:1223 (Orders DDPI), 1864:7991 (Portfolio) and 2078:12781 (Pre-login home) in file oQmZjG3jljljULiHDJ7lWc.
- **Tokens:** taken from my-orders, nomination_2, dropdown, header-dropdowns and blog, which are in `references/source-html/sell-anytime/`.
  - Inter font. Black nav with text links and a gold gradient underline on the active link.
  - Background `#f7f5f2`, ink `#322811`, sub `#6b665c`, line `#e7e3d9`, gold-ink `#a67c00`.
  - Gradient `linear-gradient(90deg,#fdf2d0,#e6b325 50%,#b38600)`.
  - Radius 20, buttons 48px tall.
  - Status pills: bad `#fdeeec`/`#b8382e`, wait `#fdf6e3`/`#a67c00`, good `#e9f6ee`/`#1e7a45`.
- **Renders:** `renders/sell-anytime/`.
- **Next:** waiting on feedback for the Inter/token pass.

## Decisions so far
- Sign-in and security removed from User details; lives on its own **Security** page in the sidebar.
- Sidebar: User details, Bank account details, Demat, Bond nomination, Reports & documents, Security, Logout.
- Edit icon: plain gold gradient pencil. Biometric toggle: gold.
- Logout dialog centred: "Are you sure you want to logout?", outlined Logout + gold Cancel.
- Reports & documents: no separators between rows; desktop = accordion, phone = bottom sheet.
- Type scale on profile pages: h1 22px, h2 18px, h3/values 14px, labels 13px. Reports uses 22/18/14 only (no 13px change).
- Sharper-corners pass was tried and reverted.

## Design tokens
- Background `#f6f4f0`, card `#fff`, ink `#2b2210`, secondary `#5a5140`, muted `#8a8273`, lines `#efe9de`
- Gold gradient `linear-gradient(100deg,#f6e7b5,#e4b83f 50%,#b68c2e)`
- Success green `#0a7a3d` on `#e8f7ee`
- Fonts: Inter (Reports, Figma), Satoshi with Inter fallback (`goldenpi-profile.html`)

## Placeholder copy to confirm
- Bank subtitle "Where your coupons and maturity payouts are credited."
- "All time" range text "Since you started investing"

## References
- `references/source-html/` — original nomination flow v1–v4 and the mobile wrapper; `sell-anytime/` holds the original Sell Anytime prototype and the 5 design-system reference pages.
- `references/screenshots/` — every screenshot shared during the design review (numbered in the order shared).
- `renders/` — PNGs rendered during the work.
- Figma: GoldenPi Web Design V2, node 696-11370 (Reports & documents). Design system section "Profile 20th nov": file oQmZjG3jljljULiHDJ7lWc, node 2078-1418.
