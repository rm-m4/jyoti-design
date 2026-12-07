# jyoti-design

GoldenPi profile area designs: User details, Bank, Demat, Security, Bond nomination flow, Reports & documents, Logout.

## Open first

| File | What it is |
|---|---|
| `designs/reports-documents-figma.html` | **Latest Reports & documents.** Desktop: accordion per report (time period chips, date range, Request report). Phone (<860px): list → bottom sheet with time-period dropdown, file type (Excel / PDF / Word), Download Now. |
| `designs/goldenpi-profile.html` | Whole profile area in one file: User details (no security section), Bank, Demat (DDPI banner + external demat), Security, Reports, Bond nomination flow, Logout dialog. Add `?page=nomination&state=active` to see nominees pre-filled. |
| `designs/reports-documents.html` | Older Reports version: radio options + single Request report button. |
| `designs/reports-mobile-playful.html` | Playful mobile exploration (coloured icon tiles). Not chosen. |

## Bond nomination flow (in `goldenpi-profile.html`)
Empty state → Nominee details (up to 3, shares must total 100%, guardian fields appear for minors, Split equally) → Review (allocation bar) → E-sign (6-digit OTP, 10:00 timer, resend) → Success (submitted to CDSL) → Active list (edit, Add another nominee hidden at 3).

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
- `references/source-html/` — original nomination flow v1–v4 and the mobile wrapper.
- `references/screenshots/` — every screenshot shared during the design review (numbered in the order shared).
- `renders/` — PNGs rendered during the work.
- Figma: GoldenPi Web Design V2, node 696-11370 (Reports & documents).
