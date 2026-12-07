# Archive

Old versions, rejected options, original inputs and PNG renders. **Don't build on anything here unless asked.** Don't read the large source files whole: `sell-anytime/source/goldenpi-dropdown.html` alone is 19 MB.

| Folder | What's in it |
|---|---|
| `profile-v1/` | First profile pass. `goldenpi-profile.html` has the whole profile area **including the full bond nomination flow** (add `?page=nomination&state=active` for pre-filled nominees). `reports-documents-figma.html` was the latest Reports version before profile v2 took it over. `reports-documents.html` is older. `reports-mobile-playful.html` was not chosen. `screenshots/1–28` are from that review round. `source/` has nomination flow v1–v4 and the mobile wrapper. |
| `profile/source/` | Inputs for profile v2: desktop v61, mobile v25. |
| `sell-anytime/` | `source/`: the original Sell Anytime prototype, plus the 5 goldenpi.com pages the tokens came from. `renders/`: PNGs. |
| `risk-o-meter/` | `source/`: desktop and mobile accordion working files. `renders/`: PNGs (the section PNGs predate the raised-band/pill change). |
| `my-orders/` | `source/`: the uploaded v1 and the Inter-pass v2. `renders/`: PNGs. |
| `orders-ddpi/` | `footer-options-rejected.html` (three footer options, none picked) and renders. |

## Bond nomination flow (in `profile-v1/goldenpi-profile.html`)
1. Empty state
2. Nominee details: up to 3 nominees, shares must total 100%, guardian fields appear for minors, "Split equally" option
3. Review, with an allocation bar
4. E-sign: 6-digit OTP, 10:00 timer, resend
5. Success: submitted to CDSL
6. Active list: edit; "Add another nominee" is hidden once there are 3
