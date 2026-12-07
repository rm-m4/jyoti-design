# Sell Anytime: notes

File: `prototype.html`. This is the base of the design system: its tokens became `design-system/tokens.css`.
Live preview: https://claude.ai/artifact/1Y9iFViNx94GSLWpCyjT5Q

Rebuilt from `archive/sell-anytime/source/sell-anytime-web-flow-original.html` in the GoldenPi design system, with better UX.
- **Pages:** Explore → Bond detail → Portfolio (Sell button per holding) → Setup (demat → DDPI → transfer, when needed) → Sell summary (price-lock timer) → OTP (6 boxes) → Order placed → My Orders (list + detail panel with tracker).
- **Modals:** How it works, Sell kit, OTP, Done, plus two guide modals.
- **Scenarios:** customer segments A/B/C/D, the 1 PM cut-off, units unavailable, and selling paused. Switch between them in the collapsed prototype-controls panel at the top right.
- **Look:** matches the logged-in Explore page (goldenpi.com/user/explore) and Figma frames 2046:7913 (Collection), 2040:4778 (My Orders), 1893:1223 (Orders DDPI), 1864:7991 (Portfolio) and 2078:12781 (Pre-login home) in file oQmZjG3jljljULiHDJ7lWc.
- **Tokens:** taken from my-orders, nomination_2, dropdown, header-dropdowns and blog, which are in `archive/sell-anytime/source/`. These are now canonical in `design-system/tokens.css`.
  - Inter font. Black nav with text links and a gold gradient underline on the active link.
  - Background `#f7f5f2`, ink `#322811`, sub `#6b665c`, line `#e7e3d9`, gold-ink `#a67c00`.
  - Gradient `linear-gradient(90deg,#fdf2d0,#e6b325 50%,#b38600)`.
  - Radius 20, buttons 48px tall.
  - Status pills: bad `#fdeeec`/`#b8382e`, wait `#fdf6e3`/`#a67c00`, good `#e9f6ee`/`#1e7a45`.
- **Renders (old):** `archive/sell-anytime/renders/`.
- **Next:** waiting on feedback for the Inter/token pass.
