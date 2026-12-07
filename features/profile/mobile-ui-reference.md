# Mobile view – reference UI (use this every time)

Source of truth: `prototype-mobile.html` (was profile-mobile-v33.html) (iPhone 15 Pro, 393 × 852). Figma copy: https://www.figma.com/design/OJtpZoVwVrEXbb3E0O6KTt

Rules
- Phone-view requests change only the mobile file. Never touch desktop unless asked.
- Don't add Figma unless asked. Send HTML as a download, not PNGs. Make the download with `python3 tools/build.py features/profile/prototype-mobile.html`, which builds the Inter font into the file.
- Only recolour existing separators; never add new dividers.

Type & colour
- Page title (h1, next to ← back arrow, inside white box): 14px / 500 / #585858, faint 1px divider #F6F6F5 below, 20px gap.
- Section headings (h2): 16px / 600 / #322811. On Reports & documents: 14px / 600.
- Bottom sheet: title 16px / 600, labels 12px #6B665C.
- Menu items and report/document rows: 14px / 500 / #585858, icons 20px, stroke 1.8, #6B665C.
- Labels: 12px #8A8273 / #6B665C. Values: 13px / 600 / #322811.

Menu (first screen)
Account details · Bank account details · Demat · Bond nomination · Reports & documents · Security · Other information · Logout

Reports & documents
- Rows: no separators, menu spacing (13px 16px, 6px gap, 12px radius, hover #F3EFE8), icons per row.
- Tapping a report opens the bottom sheet: title 16px/600, × close; "Choose time period" (12px) dropdown with soft fill #F7F5F2, no outline, opens like an accordion with radio options (Last 30 days · Current financial year (2026–27) "01 Apr '26 to today" · Previous financial year (2025–26) · All time), no dividers, hover highlight; "File type" Excel/PDF/CSV boxes 52×44 with 22px icons (PDF default, selected = #322811 outline + #FBF4E4); "Download Now" gold #DFB646, 16px/600.
- Documents download directly.

Account details
Contact (Email, Phone) and Personal details only (Profile section removed).
