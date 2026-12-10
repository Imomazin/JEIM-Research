# Master research database (fourth revision)

Hand-coded records from sources read on 9 and 10 December 2026. Coder: Claude (Anthropic) on the author's
instruction; no second coder.

| File | Content |
|---|---|
| `master_data.py` | Table A sources, Table B arrangements, sources not read |
| `master_coding.py` | Table D direction-specific codes with locators, justifications and subcategories |
| `master_other.py` | Tables C flows, E technical enforcement, F cases, G version comparisons, H exclusions |
| `master_register.py` | Flow register applications and proposition evidence matrix |
| `master_analysis.py` | Writes every count to `R4/outputs/master/` |
| `build_workbook.py` | Builds the master database workbook |

Run from the repository root:

```
python R4/master/master_analysis.py
python R4/code/directional_analysis.py        # reproduces the interim nine-document counts
python R4/master/build_workbook.py "JEIM R4 Master Research Database.xlsx"
```

Python 3.10 or later; openpyxl 3.1 for the workbook. The analysis uses the standard library only.
