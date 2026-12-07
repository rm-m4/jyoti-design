# Profile: notes

Profile area for web and phone: Account details, Bank, Demat, Bond nomination, Reports & documents, Security, Other information, Logout. This is the second design pass, iterated with Jyoti and Raman, building on desktop v61 and mobile v25.

## Files
| File | What it is |
|---|---|
| `prototype-mobile.html` | **Latest phone version** (was mobile v33). iPhone 15 Pro, 393 × 852. Reports open in a bottom sheet. |
| `prototype-desktop.html` | **Latest desktop version** (was v71). Reports open as an inline accordion with gold radio buttons. |
| `mobile-ui-reference.md` | Rules to follow every time the phone view changes. |
| `refs/` | Screenshots shared during review, numbered in the order shared. |

- Both prototypes link the shared Inter font and images in `../../design-system/`. For an offline copy to send, run `python3 tools/build.py features/profile/prototype-mobile.html`.
- These files predate `tokens.css` and still use their own colours. See "Moving older prototypes onto the tokens" in `design-system/README.md`.
- Figma (editable, auto-layout, 13 mobile screens): https://www.figma.com/design/OJtpZoVwVrEXbb3E0O6KTt. It's the "GoldenPi Profile – Mobile web" file in the GPI - Design Team space.
- Original inputs: `archive/profile/source/` (desktop v61, mobile v25). Profile v1, which has the full bond nomination flow and the older Reports versions, is in `archive/profile-v1/`.

## Working rules (from review)
- Phone-view requests change only the mobile file, and desktop requests change only the desktop file.
- Don't create or change anything in Figma unless asked.
- Share HTML files as downloads, never PNG screenshots, and don't run UI tests. Use `tools/build.py` to make the download.
- Never add new dividers. Only recolour the ones that already exist.

## Mobile: current state
- **Menu:** Account details · Bank account details · Demat · Bond nomination · Reports & documents · Security · Other information · Logout.
  - Items are 14px / 500 in #585858, with 20px icons in #6B665C at stroke 1.8.
- **Page title:** sits inside the white box with a ← arrow, 14px / 500 in #585858.
  - Below it is a 1px divider in #F6F6F5 and a 20px gap.
  - There's no subtext under the title.
- **Section headings (h2):** 16px / 600 in #322811. On Reports & documents they're 14px.
- **Account details:** Contact and Personal details only. The Profile block (investor type, risk appetite, language) was removed.
- **Reports & documents:** icon rows with menu spacing and no separators. Tapping a report opens the bottom sheet:
  - Title 16px / 600, with a × close button.
  - "Choose time period" (12px) dropdown with a #F7F5F2 fill and no outline. It opens like an accordion to show the options:
    - Last 30 days
    - Current financial year (2026–27), with "01 Apr '26 to today"
    - Previous financial year (2025–26)
    - All time
  - "File type" with Excel / PDF / CSV boxes (52×44, 22px icons). PDF is the default.
  - "Download Now" button, gold #DFB646.
- **Documents:** download directly.
- **Other information:** the page exists, but its content is to come.

## Desktop: current state
- **Sidebar:** the same items as mobile, including Other information.
- **Subtext under every page title:**
  - Account details: "Your contact and KYC details."
  - Reports & documents: "Download statements and documents."
  - Other information: "More details about your account." (placeholder)
- **Profile card:** shows "ID: RM1234".
- **Account details:**
  - The Profile block and the old subtext are removed.
  - One edit pencil sits next to "Contact" and opens both the email and phone edit forms. There are no pencils on Email or Phone.
- **Reports & documents** uses the mobile list style: icons, 14px #585858 rows, no separators and hover #F3EFE8. Each report opens an inline accordion:
  - A down arrow that flips up when the report is open.
  - The label "Choose date range".
  - Gold radio buttons: Last 30 days · FY 2026–27 · FY 2025–26 · All time.
  - A black pill "Request report" button.
  - The date line is hidden.
- **Separators:** all use one colour, rgba(50,40,17,.045).
- **Dropdowns:** lighter outline, #DDD6C9.

## Open items
- Content for **Other information** (mobile, desktop, Figma).
- Confirm the desktop subtexts for Account details and Other information.
- Mobile + Figma still show "Client ID RS20XXXXX · KYC verified" (desktop now "ID: RM1234").
- Figma: profile photo and DDPI illustration are placeholders; logo mark simplified.

## Decisions carried over from profile v1
- Sign-in and security moved out of User details onto their own **Security** page.
- Edit icon: plain gold gradient pencil. Biometric toggle: gold.
- Logout dialog is centred: "Are you sure you want to logout?", outlined Logout + gold Cancel.
- Reports & documents: no separators between rows. Desktop uses an accordion, phone a bottom sheet.
- Profile v1 type scale: h1 22px, h2 18px, h3 and values 14px, labels 13px. Reports used 22/18/14 only. Profile v2 has its own sizes (see Current state above).
- A sharper-corners pass was tried and reverted.

## Placeholder copy to confirm
- Bank subtitle "Where your coupons and maturity payouts are credited."
- "All time" range text "Since you started investing".
