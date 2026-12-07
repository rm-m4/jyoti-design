# CLAUDE.md

GoldenPi design repo (bonds, bond IPOs, FDs; B2C web and app). Jyoti, the UI/UX designer, works out the problem and solution outside Claude, then uses Claude to build an HTML prototype, iterate on it, and hand it to engineering. She then designs the same thing in Figma. This is design work, not production code: no frameworks, no build step, no tests. Keep token use low.

## Load only what the task needs
1. Always: this file, plus `features/<name>/notes.md` (and `brief.md` if it exists) for the feature being worked on.
2. Read `design-system/tokens.css` when building or restyling UI. Read `design-system/components.css` when you need component markup or styles.
3. Read `design-system/README.md` only for design-system work (promoting a component, changing tokens, inventory).
4. Don't read these unless asked: `README.md` (it's for people), `archive/`, other features, `design-system/fonts/`, `design-system/components.html`.
5. Prototypes run 35–80 KB. Search for the section you need and edit it in place. Don't read whole files, and don't rewrite a file to change one part.
6. Open a screenshot from `refs/` only when the user points to it, or when the task can't be done without it.

## Layout
- `features/<name>/` holds `brief.md` (Jyoti's input), `prototype.html` (the one live file; profile has `-desktop` and `-mobile`), `notes.md` (state, decisions, open items, handoff) and `refs/` (screenshots, numbered in the order shared; give new ones the next number).
- `features/_template/` holds starting files. A new feature is a copy of this folder.
- `design-system/` holds `tokens.css` (canonical, from Sell Anytime), `components.css`, the `components.html` gallery, `README.md` (plan, inventory, migration table) and `CHANGELOG.md`.
- `archive/` is read-only history. `tools/` has `build.py` (makes a self-contained HTML file in `dist/`) and `audit.py` (lists colours that aren't tokens).

## Design rules
- New prototypes link `tokens.css` and `components.css` and use `var(--…)`. Use no raw hex values unless the design system has nothing that fits, and then point it out.
- Phone and app prototypes set `data-platform="app"` on `<html>` and use bottom sheets instead of modals.
- Inter only. Semibold (600) is the heaviest weight. Never use bold.
- Never add new dividers. Only recolour the ones that already exist.
- Every prototype has the prototype-controls panel (`.ctl`) listing the states from the brief: empty, error, edge cases. For KYC, cover every verification outcome.
- Profile, Risk-o-Meter and My Orders predate the tokens. Move them over only when asked, or when you're editing that part anyway (see the migration table in `design-system/README.md`).
- Compliance copy (SEBI, CDSL, RBI) is never invented. Use placeholder copy and list it under "Compliance to confirm" in `notes.md`.

## Working rules
- Phone-view requests change only the mobile file. Desktop requests change only the desktop file.
- Don't create or change anything in Figma unless asked.
- Share HTML, not PNGs. When Jyoti asks to share, send or hand off a design, run `python3 tools/build.py <prototype>` and send her the file from `dist/` as a download. She doesn't need to run anything herself.
- Don't run UI tests or take screenshots unless asked.
- Work through feedback as a batch. Summarise what changed in a few lines, not the code.
- Visual micro-polish (exact px or hex nudges) is fine when asked, but don't add unrequested restyling.

## After each change
- Update `features/<name>/notes.md`. Rewrite "Current state" rather than appending to it, and add to Decisions, Rejected and Open as needed. If the user gives a new standing rule, add it here.
- Design-system changes: update `tokens.css` / `components.css`, add a line to `design-system/CHANGELOG.md`, and update the inventory in `design-system/README.md`.
- Commit and push. The container is temporary.
