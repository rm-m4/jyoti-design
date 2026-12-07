# My Orders: notes

File: `prototype.html` (desktop + phone in one file). Live preview: https://claude.ai/artifact/P3xFjUhtJzFPbHAgtagi65
It predates `tokens.css`. Its status-tag colours differ from the design-system pill tokens (see Open).

## Current state
Rebuilt from the uploaded my-orders HTML (`archive/my-orders/source/`) against Figma file mBJHCH0rxcPRbCYFwVKiSy (GoldenPi Web Design V2) and reference frames in oQmZjG3jljljULiHDJ7lWc.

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
- **Logos:** real issuer logos from goldenpi.com (S3 `production.goldenpi.com/static/images/logos/`), kept in `assets/` (named by order id). `tools/build.py` builds them into the file, so the shared copy and the artifact viewer still work.
- **Renders (old):** `archive/my-orders/renders/`. Screenshots shared in review: `refs/1–5.png`.

## Figma
- New file **GoldenPi – My Orders (Desktop + Mobile)**: https://www.figma.com/design/vBdEM4P35DQzzL40R3q9rt (GPI - Design Team). Sections "Desktop – all cases" (8 screens) and "Mobile – all cases" (12 screens), auto-layout, local components (Order card / Desktop, Order card / Phone, logos, DDPI lock).
- **Out of date vs HTML:** the Figma sync of the latest changes (two-line desktop card, tag colours/weights, status-note format, logos without outline, "Authorisation pending") was declined and is not applied yet.
- Issuer logos other than Neogrowth are initial-tile placeholders in Figma ("Logo / …" components) — paste real logos once.

## Open items
- Run the Figma sync above when approved.
- Confirm copy: "Questions about an order? Our team is here to help."
- Dishman panel has no status note, so its order date/time is not shown in the panel.
- Status-tag colours here (bad `#fde3e0`/`#b42318`, wait `#fcefc7`/`#8a6500`, good `#dcf3e5`/`#17663a`) differ from `--err-*`, `--amb-*`, `--ok-*` in `design-system/tokens.css`. Decide which set wins and update the other.
