# Orders page: DDPI activation CTA, notes

File: `prototype.html`. The dark callouts in it are design notes.

Where to put "Activate DDPI" on goldenpi.com/profile/orders next to "Download Deal sheet". Screenshots 29–34 in `refs/` are the brief and feedback.

- **Problem:** the first idea had Download and DDPI as twin gold links in one footer row (screenshot 31). They looked equally important, but Download is a file link and DDPI starts a multi-step, account-level flow.
- **Current layout** (render `archive/orders-ddpi/renders/orders-ddpi-latest.png`):
  1. **Page banner** above "Pending order", the same card as the Demat page: "Sell your bonds anytime, in one tap" + Activate DDPI. Shown until DDPI is active.
  2. **Pending Early Sell order (Dishman):** status pill "Awaiting authorisation" + Cancel in the header. The order details row includes Type = Early Sell. Download Deal sheet is a quiet gold link under the details. Below it, a cream strip: "**Your sale authorisation timed out.** Activate DDPI once, and this and every future sale goes through without authorising each time." with the Activate DDPI button on the right.
  3. **Settled Buy order (Neogrowth):** Download Deal sheet only, no DDPI.
- **Decided:**
  - "Try again" removed from the strip; Activate DDPI is the only action there.
  - The footer row with a "Skip authorising every sale" label + button was rejected (screenshot 33). `archive/orders-ddpi/footer-options-rejected.html` holds three other footer options (render in `archive/orders-ddpi/renders/`); none were picked.
  - Explored and dropped: Activate DDPI left-aligned under the message, and an info line "One-time setup with CDSL, takes about 2 minutes. You can revoke DDPI anytime."
- **Figma** (file oQmZjG3jljljULiHDJ7lWc, page "Final - Portfolio"):
  - Node 1893:1223 "Orders – DDPI (810)", 810 wide, with components in 1893:1212.
  - Node 1888:1187 is an earlier 1240-wide version, with components in 1888:1176.
- **Open:**
  - The 810 Figma frame still shows "Try again" and does not match the design system exactly. Next pass: the exact Holdings-tab button (gradient `#fdf2d0 → #e6b325 → #b38600`, 36px tall, 12px Semi Bold uppercase with 1px letter spacing), cards white with a `#e7e3d9` 1px stroke and radius 20, section titles 16 `#a67c00`, metric labels 14 Medium and values 18 Semi Bold in `#514834`, tags `#fff3df`/`#f59e0b`, everything in auto-layout. Satoshi can't be loaded by the Figma tool, so Inter Semi Bold stands in for Bold.
  - Confirm the copy "takes about 2 minutes" / "revoke anytime" against the real CDSL flow if the info line comes back.
