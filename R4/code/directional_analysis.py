"""Directional comparison of coded governance dimensions (see R4/methodology/directional-codebook.md).

Descriptive only: counts with denominators; no inferential statistics because codes cluster within
documents and the documents are not a probability sample.
"""
import pathlib
import pandas as pd

R4 = pathlib.Path(__file__).resolve().parents[1]
DIMS = ['PUR', 'DER', 'ONW', 'VER', 'ENF', 'PTM', 'COM']
MAIN = {'Restrictive': 3, 'Qualified': 2, 'Silent': 1, 'Permissive': 0}
SENS = {'Restrictive': 2, 'Qualified': 1, 'Silent': 0, 'Permissive': 0}


def compare(a, b, scale):
    return 'MFR stronger' if scale[b] > scale[a] else 'SRC stronger' if scale[a] > scale[b] else 'Equal'


def main():
    df = pd.read_csv(R4 / 'evidence/source-verification/directional-coding.csv')
    long = df.melt(id_vars=['doc_id', 'doc_type', 'direction'], value_vars=DIMS, var_name='dim', value_name='code')
    inscope = long[~long.code.isin(['Outside scope', 'No flow'])]
    dist = pd.crosstab(inscope.direction, inscope.code).reindex(columns=list(MAIN), fill_value=0)
    dist['n_cells'] = dist.sum(axis=1)
    rows = []
    for doc, g in df.groupby('doc_id'):
        s = g.set_index('direction')
        if not {'SRC>MFR', 'MFR>USR'} <= set(s.index):
            continue
        for d in DIMS:
            a, b = s.loc['SRC>MFR', d], s.loc['MFR>USR', d]
            if a in MAIN and b in MAIN:
                rows.append(dict(doc=doc, doc_type=g.doc_type.iloc[0], dim=d, src=a, mfr=b,
                                 main=compare(a, b, MAIN), sens=compare(a, b, SENS)))
    cmp = pd.DataFrame(rows)
    out = R4 / 'outputs'
    out.mkdir(exist_ok=True)
    dist.to_csv(out / 'directional-category-distribution.csv')
    cmp.to_csv(out / 'directional-paired-comparisons.csv', index=False)
    print(dist)
    print(cmp['main'].value_counts().to_dict(), cmp['sens'].value_counts().to_dict(), len(cmp), cmp.doc.nunique())
    thin = cmp.doc.isin(['BAU', 'IDW'])
    print('excluding thin notices', cmp.loc[~thin, 'main'].value_counts().to_dict())


if __name__ == '__main__':
    main()
