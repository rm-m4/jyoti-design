# jyoti-design

GoldenPi design prototypes (bonds, bond IPOs, FDs) and the GoldenPi design system for web and app. Everything is standalone HTML: open a file in a browser. No build is needed while working.

## Live work
| Feature | Prototype | Notes |
|---|---|---|
| Profile (web + phone) | `features/profile/prototype-desktop.html`, `prototype-mobile.html` | `features/profile/notes.md` |
| Sell Anytime | `features/sell-anytime/prototype.html` | `features/sell-anytime/notes.md` |
| Credit Risk-o-Meter | `features/risk-o-meter/prototype.html` | `features/risk-o-meter/notes.md` |
| My Orders (web + phone) | `features/my-orders/prototype.html` | `features/my-orders/notes.md` |
| Orders page: DDPI CTA | `features/orders-ddpi/prototype.html` | `features/orders-ddpi/notes.md` |

Next up: onboarding and KYC. Start it from `features/_template/`.

## Layout
```
CLAUDE.md          rules for Claude sessions
design-system/     tokens.css, components.css, components.html (gallery), README (plan + inventory), CHANGELOG
features/<name>/   brief.md · prototype.html · notes.md · refs/ (screenshots, numbered in the order shared)
features/_template starting files for a new feature
archive/           old versions, rejected options, original inputs, PNG renders (see archive/README.md)
tools/             build.py (self-contained HTML to share) · audit.py (colours that aren't tokens)
dist/              output of build.py, not committed
```

## How a design moves through the repo
1. **Brief.** Jyoti works out the problem and solution outside Claude, then copies `features/_template/` to `features/<name>/` and fills in `brief.md`.
2. **Build.** Claude builds `prototype.html` from the brief, using the design-system tokens and components, with a prototype-controls panel listing every state.
3. **Iterate.** Send numbered, batched feedback with cropped screenshots saved to `refs/`. Claude handles structure, flows, states and copy. Fine visual polish happens in Figma.
4. **Freeze.**
   - Run `python3 tools/audit.py` and replace stray colours with tokens.
   - Fill in the Handoff section of `notes.md`.
   - Run `python3 tools/build.py features/<name>/prototype.html` and send `dist/<name>-prototype.html` to engineering.
5. **Figma.** Jyoti designs the screens in Figma. Anything reused across features gets promoted into the design system (see `design-system/README.md`).

## Figma
- Design system section "Profile 20th nov": file oQmZjG3jljljULiHDJ7lWc, node 2078-1418.
- GoldenPi Web Design V2: node 696-11370 (Reports & documents).
- Feature files are linked in each `notes.md`.
