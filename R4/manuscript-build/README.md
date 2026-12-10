# R4 manuscript build

Scripts that produce the clean and tracked R4 manuscripts. Manuscript text, the R3 file and the reference list are kept out of this public repository to protect blind review.

1. `baseline2.py` rebuilds the consolidated R3 text from the converted proof (struck-through text removed).
2. `prep.py` turns the R4 source into blocks, generates Table III and Table BI from `R4/evidence/source-verification/directional-coding.csv` (with assertions on the reported totals) and aligns R4 paragraphs with the R3 baseline.
3. `build.js` (docx 9.8) writes the clean and tracked Word files; `fixdel.py` marks fully deleted paragraphs.
4. Check: accepting all tracked changes reproduces the clean file (0 differing lines on 10 December 2026).
