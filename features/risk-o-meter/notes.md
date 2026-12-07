# Credit Risk-o-Meter: notes

File: `prototype.html`. It predates `tokens.css` and uses its own colours. Move it onto the tokens when it's next edited.
Live preview: https://claude.ai/artifact/PSNCsEeY1Eb5gh8SYtPo5B

Shows the credit risk of a bond (by ISIN) on the SEBI credit risk-o-meter. Sits as an accordion in the bond page's "Documents and More" section, between Documents and Other Bond Details.
- **Sizes:** desktop card 791px wide (Figma GoldenPi Web Design V2, node 361-6929), phone card 366px (node 361-7748).
- **Bands and colours (SEBI table):**

  | Band | Long-term | Short-term | Colour |
  |---|---|---|---|
  | Lowest credit risk | AAA | A1+ | Irish Green `#08A04B` |
  | Very low credit risk | AA+, AA, AA− | A1 | Chartreuse `#7FFF00` |
  | Low credit risk | A+, A, A− | A2 | Neon Yellow `#FFFF33` |
  | Moderate credit risk | BBB+, BBB, BBB− | A3 | Caramel `#C68E17` |
  | Moderate risk of default | BB+, BB, BB− | A4+ | Dark Orange `#FF8C00` |
  | High to very high risk of default | B+ and below (B, C, D) | A4, D | Red `#F70D1A` |
- **Rules:** when agencies differ, the lowest rating sets the band. Needle points at the notch (+ left, flat middle, − right). Unrated/withdrawn = empty meter, "Not rated".
- **Layout:** thin flat colour ring with white gaps; long-term ratings inside each band, tilted with the arc, left-aligned, semibold (red band reads "B+ and below"); short band names curved outside ("Lowest risk", "Very low risk", "Low risk", "Moderate risk", "Moderate default risk", "High default risk"). The bond's band is raised slightly with a soft shadow and its name is semibold. Slim dark needle with round hub.
- **Below the meter:** big rating (e.g. AA) and a pill with the band name, tinted with the band colour. Details panel: Rating Agency / Credit Rating / Instrument Type (Unsecured in red) — right of the meter on desktop, stacked below on phone. One "Disclaimer." paragraph (SEBI wording, Note merged in). No separator above the disclaimer.
- **Type:** Inter; semibold (600) instead of bold everywhere.
- **Figma:** "GoldenPi Credit Risk-o-Meter" (GPI - Design Team) https://www.figma.com/design/lNXO4Zy3RQkzh7sObcKUIQ — components `Risk-o-Meter / Gauge` and `Risk-o-Meter / Details`, frames `Credit Risk-o-Meter / Desktop (791)` and `/ Mobile (366)`, all auto layout. Curved band names are per-letter text (Figma text-on-path only rendered the first letter). Figma still has the softer remark pill; the HTML has the stronger pill the user asked to go back to.
- **To confirm:** short band names and "B+ and below" vs SEBI's official wording (compliance); lowest-rating rule; preview buttons are demo only (production reads ratings from the ISIN).
- **Files:** working sources in `archive/risk-o-meter/source/`, renders in `archive/risk-o-meter/renders/` (section PNGs predate the raised-band/pill change), screenshots shared in review in `refs/`.
