# Typography for Chinese workplace reports

Use the [字体样本馆](https://ian370752-ai.github.io/work-report-studio/typography.html) to compare Chinese, Latin, and numeric faces and try pairings with the same report content.

- Choose roles, not a single font for everything: Chinese headings/body; Latin headings or prose if present; numeric values and notes. Carry typography choices from the approved preview to the export.
- For dense reports choose a legible Chinese sans for body text. For longer research reports a Chinese serif can work, but compare it on the actual screen size. Use expressive faces for a short title only unless the user approves otherwise.
- Put comparable values in tabular numerals where the chosen font supports them (`font-variant-numeric: tabular-nums`). Keep exact numbers, separators, signs, units and precision; font selection must never change data.
- Support Chinese font fallback explicitly, especially when an English font such as Manrope is requested. A demo subset is for the sample characters only. Never imply a font is embedded in the delivered report if it depends on the user's system. For true offline fidelity, embed only properly licensed font data covering the report's actual characters, or use the approved local fallbacks and state the limitation.
- Verify the exported HTML reproduces titles and numerical alignment on desktop and narrow widths; include at least a mixed Chinese/English line and a signed percentage or monetary amount in the check.
