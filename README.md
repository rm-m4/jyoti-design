# jyoti-design

GoldenPi designs: the profile area (User details, Bank, Demat, Security, Bond nomination flow, Reports & documents, Logout), the **Sell Anytime** web flow and the **Credit Risk-o-Meter**.

## Open first

| File | What it is |
|---|---|
| `designs/goldenpi-my-orders.html` | **Latest My Orders page** (desktop + phone, single self-contained file with logos embedded). Live preview: https://claude.ai/artifact/P3xFjUhtJzFPbHAgtagi65 |
| `designs/profile-v2/` | **Latest profile pass (desktop + mobile web).** `profile-desktop.html`, `profile-mobile.html` (iPhone 15 Pro, Inter embedded), rules in `MOBILE-UI-REFERENCE.md`, progress + open items in its `README.md`. Figma: https://www.figma.com/design/OJtpZoVwVrEXbb3E0O6KTt |
| `designs/credit-risk-o-meter.html` | **Latest Credit Risk-o-Meter** (SEBI credit risk meter for a bond, in the bond page's "Documents and more" accordion). Needle swings in on load; "Preview rating" buttons move it between bands. Live preview: https://claude.ai/artifact/PSNCsEeY1Eb5gh8SYtPo5B |
| `designs/goldenpi-sell-anytime.html` | **Latest Sell Anytime web flow.** Clickable prototype covering Explore, bond detail, portfolio, setup, sell summary, OTP, order placed and My Orders. Live preview: https://claude.ai/artifact/1Y9iFViNx94GSLWpCyjT5Q |
| `designs/orders-ddpi.html` | **Orders page with the DDPI activation CTA.** Page banner, pending Early Sell card with a DDPI strip, settled card with Download only. The dark callouts are design notes. |
| `designs/reports-documents-figma.html` | **Latest Reports & documents.** Desktop: accordion per report (time period chips, date range, Request report). Phone (<860px): list → bottom sheet with time-period dropdown, file type (Excel / PDF / Word), Download Now. |
| `designs/goldenpi-profile.html` | Whole profile area in one file: User details (no security section), Bank, Demat (DDPI banner + external demat), Security, Reports, Bond nomination flow, Logout dialog. Add `?page=nomination&state=active` to see nominees pre-filled. |
| `designs/reports-documents.html` | Older Reports version: radio options + single Request report button. |
| `designs/reports-mobile-playful.html` | Playful mobile exploration (coloured icon tiles). Not chosen. |

## Bond nomination flow (in `goldenpi-profile.html`)
Empty state → Nominee details (up to 3, shares must total 100%, guardian fields appear for minors, Split equally) → Review (allocation bar) → E-sign (6-digit OTP, 10:00 timer, resend) → Success (submitted to CDSL) → Active list (edit, Add another nominee hidden at 3).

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

## Credit Risk-o-Meter (`credit-risk-o-meter.html`)
Shows the credit risk of a bond (by ISIN) on the SEBI credit risk-o-meter. Sits as an accordion in the bond page's "Documents and More" section, between Documents and Other Bond Details.
- **Sizes:** desktop card 791px wide (Figma GoldenPi Web Design V2, node 361-6929), phone card 366px (node 361-7748).
- **Bands and colours (SEBI table):**

  | Band | Long-term | Short-term | Colour |
  |---|---|---|---|
  | Lowest credit risk | AAA | A1+ | Irish Green `#08A04B` |
  | Very low credit risk | AA+, AA, AA− | A1 | Chartreuse `#7FFF00` |
  | Low credit risk | A+, A, A− | A2 | Neon Yellow `#FFFF33` |
  | Moderate credit risk | BBB+, BBB, BBB− | A3 | Caramel `#C68E17` |
  | Moderate risk of default | BB+, BB, BB− | A4+ | Dark Orange `#FF8C00` |
  | High to very high risk of default | B+ and below (B, C, D) | A4, D | Red `#F70D1A` |
- **Rules:** when agencies differ, the lowest rating sets the band. Needle points at the notch (+ left, flat middle, − right). Unrated/withdrawn = empty meter, "Not rated".
- **Layout:** thin flat colour ring with white gaps; long-term ratings inside each band, tilted with the arc, left-aligned, semibold (red band reads "B+ and below"); short band names curved outside ("Lowest risk", "Very low risk", "Low risk", "Moderate risk", "Moderate default risk", "High default risk"). The bond's band is raised slightly with a soft shadow and its name is semibold. Slim dark needle with round hub.
- **Below the meter:** big rating (e.g. AA) and a pill with the band name, tinted with the band colour. Details panel: Rating Agency / Credit Rating / Instrument Type (Unsecured in red) — right of the meter on desktop, stacked below on phone. One "Disclaimer." paragraph (SEBI wording, Note merged in). No separator above the disclaimer.
- **Type:** Inter; semibold (600) instead of bold everywhere.
- **Figma:** "GoldenPi Credit Risk-o-Meter" (GPI - Design Team) https://www.figma.com/design/lNXO4Zy3RQkzh7sObcKUIQ — components `Risk-o-Meter / Gauge` and `Risk-o-Meter / Details`, frames `Credit Risk-o-Meter / Desktop (791)` and `/ Mobile (366)`, all auto layout. Curved band names are per-letter text (Figma text-on-path only rendered the first letter). Figma still has the softer remark pill; the HTML has the stronger pill the user asked to go back to.
- **To confirm:** short band names and "B+ and below" vs SEBI's official wording (compliance); lowest-rating rule; preview buttons are demo only (production reads ratings from the ISIN).
- **Files:** working sources in `references/source-html/riskometer/`, renders in `renders/riskometer/` (section PNGs predate the raised-band/pill change), screenshots shared in review in `references/screenshots/riskometer/`.

## Orders page: DDPI activation CTA (`designs/orders-ddpi.html`)
Where to put "Activate DDPI" on goldenpi.com/profile/orders next to "Download Deal sheet". Screenshots 29–34 are the brief and feedback.

- **Problem:** the first idea had Download and DDPI as twin gold links in one footer row (screenshot 31). They looked equally important, but Download is a file link and DDPI starts a multi-step, account-level flow.
- **Current layout** (render `renders/orders-ddpi/orders-ddpi-latest.png`):
  1. **Page banner** above "Pending order", the same card as the Demat page: "Sell your bonds anytime, in one tap" + Activate DDPI. Shown until DDPI is active.
  2. **Pending Early Sell order (Dishman):** status pill "Awaiting authorisation" + Cancel in the header. The order details row includes Type = Early Sell. Download Deal sheet is a quiet gold link under the details. Below it, a cream strip: "**Your sale authorisation timed out.** Activate DDPI once, and this and every future sale goes through without authorising each time." with the Activate DDPI button on the right.
  3. **Settled Buy order (Neogrowth):** Download Deal sheet only, no DDPI.
- **Decided:**
  - "Try again" removed from the strip; Activate DDPI is the only action there.
  - The footer row with a "Skip authorising every sale" label + button was rejected (screenshot 33). `designs/orders-ddpi-footer-options.html` holds three other footer options (render `footer-options-rejected.png`); none were picked.
  - Explored and dropped: Activate DDPI left-aligned under the message, and an info line "One-time setup with CDSL, takes about 2 minutes. You can revoke DDPI anytime."
- **Figma** (file oQmZjG3jljljULiHDJ7lWc, page "Final - Portfolio"):
  - Node 1893:1223 "Orders – DDPI (810)", 810 wide, with components in 1893:1212.
  - Node 1888:1187 is an earlier 1240-wide version, with components in 1888:1176.
- **Open:**
  - The 810 Figma frame still shows "Try again" and does not match the design system exactly. Next pass: the exact Holdings-tab button (gradient `#fdf2d0 → #e6b325 → #b38600`, 36px tall, 12px Semi Bold uppercase with 1px letter spacing), cards white with a `#e7e3d9` 1px stroke and radius 20, section titles 16 `#a67c00`, metric labels 14 Medium and values 18 Semi Bold in `#514834`, tags `#fff3df`/`#f59e0b`, everything in auto-layout. Satoshi can't be loaded by the Figma tool, so Inter Semi Bold stands in for Bold.
  - Confirm the copy "takes about 2 minutes" / "revoke anytime" against the real CDSL flow if the info line comes back.

## My Orders (`goldenpi-my-orders.html`)
Rebuilt from the uploaded my-orders HTML (`references/source-html/my-orders/`) against Figma file mBJHCH0rxcPRbCYFwVKiSy (GoldenPi Web Design V2) and reference frames in oQmZjG3jljljULiHDJ7lWc.

- **Tabs:** Bonds / IPO / FD. Selection pill per Figma 11838:9320 — caps, 12px SemiBold, gold gradient active pill, white track with gold bottom hairline. Phone: full-width toggle.
- **Desktop card (2 lines):** logo 42px (no outline) · name 15 SemiBold | amount 15 SemiBold; line 2 `BUY` (green #0a8a43, SemiBold) • units • YTM • date | status tag under the amount (one right-aligned column). Padding 28/32, 16px between cards. No arrow on desktop. Selected card = 2px gold bottom stroke only; hover lifts 2px; no focus ring on mouse click.
- **Phone card (3 lines):** name | amount ›; details | date; status tag below. Arrow kept on phone.
- **Status tags:** sentence case always (enforced in JS), Regular 400, 12px, padding 3/10. Colours: bad `#fde3e0`/`#b42318`, wait `#fcefc7`/`#8a6500`, good `#dcf3e5`/`#17663a`. Same style in cards and panel header.
- **Statuses:** Failed, Authorisation pending (was "Awaiting authorisation"), Processing, Settled, Cancelled, Pending, Allotted, Booked.
- **Right panel (desktop) / details page (phone):** head (logo, name, View details, tag) → amount → status note → CTA → Order details accordion (separator above, minimal rows). Status note: small coloured icon + grey title (13 Medium `#8a8a8a`) + "– date, time" (13 Medium, ink) on one line, message 12px below.
- **CTAs:** Checkout and Activate DDPI = gold gradient 48px pill, SemiBold. Phone details: sticky bottom dock for the next step. Deal Sheet / FD Receipt = outline button inside the card. No UPI line.
- **Early Sell / DDPI (Dishman):** in-card DDPI nudge per Figma 2028:4450 (white, `#fdf3d4` border, r25, 56px lock, 16/13 text, "Activate DDPI →" text link). Desktop panel shows only the Activate DDPI button + Cancel order. Phone uses the rail card per Figma 2028:4226 (43px lock, 13.65/12 text). Copy: "Activate DDPI for your Early Sell" / "Please complete DDPI soon for smooth execution of your Early Sell transaction."
- **Section labels:** ONGOING / PAST, Inter 13 SemiBold caps, 0.7px tracking, `#A67C00`.
- **Need Help card:** "Need Help?" + gold headset, "Questions about an order? Our team is here to help.", outlined Contact Us ↗ (2-line subtext).
- **Type rule:** Inter only, no Bold anywhere — SemiBold max (font-synthesis rule removed so fallback fonts still render SemiBold).
- **Logos:** real issuer logos from goldenpi.com (S3 `production.goldenpi.com/static/images/logos/`), embedded as data URIs so they render inside the artifact viewer.
- **Renders:** `renders/my-orders/`. Screenshots shared in review: `references/screenshots/my-orders/1-5.png`.

### Figma
- New file **GoldenPi – My Orders (Desktop + Mobile)**: https://www.figma.com/design/vBdEM4P35DQzzL40R3q9rt (GPI - Design Team). Sections "Desktop – all cases" (8 screens) and "Mobile – all cases" (12 screens), auto-layout, local components (Order card / Desktop, Order card / Phone, logos, DDPI lock).
- **Out of date vs HTML:** the Figma sync of the latest changes (two-line desktop card, tag colours/weights, status-note format, logos without outline, "Authorisation pending") was declined and is not applied yet.
- Issuer logos other than Neogrowth are initial-tile placeholders in Figma ("Logo / …" components) — paste real logos once.

### Open items
- Run the Figma sync above when approved.
- Confirm copy: "Questions about an order? Our team is here to help."
- Dishman panel has no status note, so its order date/time is not shown in the panel.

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
