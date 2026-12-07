# GoldenPi design system (web + app)

One system for goldenpi.com and the GoldenPi app, covering bonds, bond IPOs, FDs, onboarding and KYC. It grows from shipped features rather than being designed up front.

## Files
| File | What it is | Read it? |
|---|---|---|
| `tokens.css` | Colour, type, space, radius, elevation and sizes. A `[data-platform="app"]` layer holds the phone values. | Yes, it's short |
| `components.css` | Base styles for every component, using tokens only | When building or changing UI |
| `components.html` | Gallery, with a Web / App toggle. Open it in a browser. | Only to look at, not needed as context |
| `CHANGELOG.md` | Every token or component change, dated | When syncing Figma |
| `fonts/inter.css` | Inter, embedded for offline use (120 KB) | **Never.** Only link to it. |
| `assets/` | Shared images: avatar, DDPI illustration | No |

## Sources of truth
- **Visuals:** the Figma library is the source of truth. Token names in Figma variables match `tokens.css` (for example `ink`, `gold-ink`, `ok-bg`).
- **Behaviour and states:** the HTML prototypes are the source of truth.
- If the two disagree, fix whichever one is behind and log it in `CHANGELOG.md`.

## Web vs app
- **Shared:** all colours, the font, radius names, spacing, components and copy tone.
- **Different, set in the `data-platform="app"` layer:**
  - smaller type scale
  - card padding 16
  - radius 16
  - 48px minimum touch target
  - overlays are bottom sheets instead of modals
  - navigation (top nav on web; a bottom tab bar in the app, not designed yet)
- App values are a **draft** until they're checked against the live app.

## How it grows
1. **Build in the feature.** New UI is made in `features/<name>/prototype.html` using existing tokens and components. New styles stay in that file's `<style>`.
2. **Promote when used twice.** If a pattern is used in two features and signed off, move it into `components.css`, add it to the gallery, set it to `draft` below and log it in `CHANGELOG.md`.
3. **Mark it stable** once it's in the Figma library and engineering has built it.
4. **Audit before freezing a feature.** Run `python3 tools/audit.py`. It lists colours that aren't tokens, runs locally and uses no AI tokens. Either replace each one with a token or propose a new token.

## Inventory
Status: `stable` = in code, Figma and production · `draft` = in `components.css`, not confirmed · `todo` = needed, not designed.

| Item | Web | App | Notes |
|---|---|---|---|
| Colour, type, space, radius tokens | draft | draft | From Sell Anytime. Not yet in Figma variables. |
| Button (gold / outline / black / link, sm / xs) | draft | draft | `xs` = Holdings-tab style, uppercase 12 |
| Status pill, tag, chip | draft | draft | My Orders uses different pill colours (see features/my-orders/notes.md). Pick one set. |
| Card | draft | draft | |
| Form field (input, hint, error) | draft | draft | Needed for KYC |
| OTP boxes (6) | draft | draft | Used in nomination e-sign, Sell Anytime |
| Banner (nudge / error) | draft | draft | DDPI banner |
| List row (menu / report) | draft | draft | No separators |
| Stepper | draft | draft | Sell setup; onboarding / KYC |
| Modal (web) / bottom sheet (app) | draft | draft | |
| Prototype controls panel | — | — | Design-only |
| Top nav | todo | — | Black, gold underline (in Sell Anytime) |
| Bottom tab bar | — | todo | |
| Bond card / bond detail header | todo | todo | In Sell Anytime, not yet extracted |
| Credit Risk-o-Meter | todo | todo | In `features/risk-o-meter` |
| Allocation bar (nominee split) | todo | todo | In the archived profile v1 |
| Empty / loading / success states | todo | todo | |
| KYC: document upload, selfie / video KYC, PAN / Aadhaar / bank check results | todo | todo | Comes with onboarding |

## Moving older prototypes onto the tokens
Profile, Risk-o-Meter and My Orders were built before tokens.css existed and use their own colours. Move each one when it's next edited. Don't do a big-bang repaint. Known differences:

| Old (profile) | Token |
|---|---|
| bg `#f6f4f0` | `--bg` `#f7f5f2` |
| ink `#2b2210` | `--ink` `#322811` |
| gradient `#f6e7b5 → #e4b83f → #b68c2e` | `--grad` |
| mobile sub `#585858` | `--sub` `#6b665c` (**to confirm:** the mobile rows were tuned to #585858 in review) |
| mobile button gold `#DFB646` | `--grad` (**to confirm**) |
| lines `#efe9de` / `#ece7dd` | `--line` `#e7e3d9` |
| Satoshi (goldenpi-profile.html) | Inter |

## Keeping it in step with Figma
- Only when Jyoti asks: Claude can push tokens to Figma variables or read changes back with the Figma tools. This is a big job, so do it once per batch of changes, not per edit.
- Otherwise Jyoti updates Figma herself, using `CHANGELOG.md` as the list of what changed.
