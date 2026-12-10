"""Manufacturing and business-services delivery measures for OECD ICIO tables.

Reproduces the R3 measures (Section 4.2 and Appendix B of JEIM-05-2026-0889.R3) on the
2018 edition and computes harmonised equivalents on the 2026 edition.

Definitions (z_ij = value supplied by country-industry i and used as intermediate input by j):
    F_MB = sum_{i in M} sum_{j in B} z_ij     manufacturing to business services
    F_BM = sum_{i in B} sum_{j in M} z_ij     business services to manufacturing
    F_MM = sum_{i in M} sum_{j in M} z_ij     within manufacturing
    RFI  = (F_MB + F_BM) / F_MM
    AI   = (F_BM - F_MB) / (F_BM + F_MB)
Monetary deliveries only; nothing here measures data exchange or governance.
"""
import numpy as np
import pandas as pd

# ---------------------------------------------------------------- classifications
IND2018 = ['D01T03', 'D05T06', 'D07T08', 'D09', 'D10T12', 'D13T15', 'D16', 'D17T18', 'D19', 'D20T21',
           'D22', 'D23', 'D24', 'D25', 'D26', 'D27', 'D28', 'D29', 'D30', 'D31T33', 'D35T39', 'D41T43',
           'D45T47', 'D49T53', 'D55T56', 'D58T60', 'D61', 'D62T63', 'D64T66', 'D68', 'D69T82', 'D84',
           'D85', 'D86T88', 'D90T96', 'D97T98']
GROUPS2018 = {
    'M': IND2018[4:20],
    'B': ['D58T60', 'D61', 'D62T63', 'D64T66', 'D68', 'D69T82'],
    'O': ['D45T47', 'D49T53', 'D55T56', 'D84', 'D85', 'D86T88', 'D90T96', 'D97T98'],
    'P': ['D01T03', 'D05T06', 'D07T08', 'D09', 'D35T39', 'D41T43'],
}
IND2026 = ['A01', 'A02', 'A03', 'B05', 'B06', 'B07', 'B08', 'B09', 'C10T12', 'C13T15', 'C16', 'C17_18',
           'C19', 'C20', 'C21', 'C22', 'C23', 'C24A', 'C24B', 'C25', 'C26', 'C27', 'C28', 'C29', 'C301',
           'C302T309', 'C31T33', 'D', 'E', 'F', 'G', 'H49', 'H50', 'H51', 'H52', 'H53', 'I', 'J58T60',
           'J61', 'J62_63', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T']
# 2026 activity -> 2018 industry (many-to-one); verified against ISIC Rev.4 ranges in both ReadMe files
CONCORD = {
    'A01': 'D01T03', 'A02': 'D01T03', 'A03': 'D01T03', 'B05': 'D05T06', 'B06': 'D05T06', 'B07': 'D07T08',
    'B08': 'D07T08', 'B09': 'D09', 'C10T12': 'D10T12', 'C13T15': 'D13T15', 'C16': 'D16', 'C17_18': 'D17T18',
    'C19': 'D19', 'C20': 'D20T21', 'C21': 'D20T21', 'C22': 'D22', 'C23': 'D23', 'C24A': 'D24', 'C24B': 'D24',
    'C25': 'D25', 'C26': 'D26', 'C27': 'D27', 'C28': 'D28', 'C29': 'D29', 'C301': 'D30', 'C302T309': 'D30',
    'C31T33': 'D31T33', 'D': 'D35T39', 'E': 'D35T39', 'F': 'D41T43', 'G': 'D45T47', 'H49': 'D49T53',
    'H50': 'D49T53', 'H51': 'D49T53', 'H52': 'D49T53', 'H53': 'D49T53', 'I': 'D55T56', 'J58T60': 'D58T60',
    'J61': 'D61', 'J62_63': 'D62T63', 'K': 'D64T66', 'L': 'D68', 'M': 'D69T82', 'N': 'D69T82', 'O': 'D84',
    'P': 'D85', 'Q': 'D86T88', 'R': 'D90T96', 'S': 'D90T96', 'T': 'D97T98',
}
assert set(CONCORD) == set(IND2026) and set(CONCORD.values()) == set(IND2018)

# R3 specifications of the business-services group, in 2018 codes
SPECS2018 = {
    'All six (B)': GROUPS2018['B'],
    'Excl. D64T66': ['D58T60', 'D61', 'D62T63', 'D68', 'D69T82'],
    'Excl. D68': ['D58T60', 'D61', 'D62T63', 'D64T66', 'D69T82'],
    'Excl. D64T66 and D68': ['D58T60', 'D61', 'D62T63', 'D69T82'],
    'ISIC J': ['D58T60', 'D61', 'D62T63'],
    'D62T63': ['D62T63'],
    'D69T82': ['D69T82'],
}
SPLIT = {'CN1': 'CHN', 'CN2': 'CHN', 'MX1': 'MEX', 'MX2': 'MEX'}


def to2026(codes2018):
    return [k for k, v in CONCORD.items() if v in codes2018]


def classification(edition):
    if edition == 2018:
        return IND2018, GROUPS2018, SPECS2018
    groups = {g: to2026(c) for g, c in GROUPS2018.items()}
    specs = {k: to2026(v) for k, v in SPECS2018.items()}
    specs['M only (new in 2026)'] = ['M']
    specs['N only (new in 2026)'] = ['N']
    return IND2026, groups, specs


# ---------------------------------------------------------------- parsing
def parse_label(label, industries):
    """Split 'CTY_IND' where both parts may contain underscores, using the known industry list."""
    for ind in sorted(industries, key=len, reverse=True):
        if label.endswith('_' + ind):
            return label[: -len(ind) - 1], ind
    return None, None


def economy(cty):
    return SPLIT.get(cty, cty)


def is_identified(eco):
    """Identified economies are three-letter country codes; ROW and regional aggregates are not."""
    return len(eco) == 3 and eco.isalpha() and eco != 'ROW'


def intermediate_block(df, industries):
    """Return Z (rows supplier, columns user) and label metadata, keeping only country-industry labels."""
    rows = [l for l in df.index if parse_label(str(l), industries)[0] is not None]
    cols = [l for l in df.columns if parse_label(str(l), industries)[0] is not None]
    Z = df.loc[rows, cols].astype(float)
    meta_r = pd.DataFrame([parse_label(str(l), industries) for l in rows], index=rows, columns=['cty', 'ind'])
    meta_c = pd.DataFrame([parse_label(str(l), industries) for l in cols], index=cols, columns=['cty', 'ind'])
    for m in (meta_r, meta_c):
        m['eco'] = m['cty'].map(economy)
    return Z, meta_r, meta_c


def check_block(Z, meta_r, meta_c, n_ind):
    out = {
        'rows': Z.shape[0], 'cols': Z.shape[1],
        'square_and_aligned': list(Z.index) == list(Z.columns),
        'blocks_complete': bool((meta_r.groupby('cty').size() == n_ind).all()),
        'all_numeric_nonnegative': bool(np.isfinite(Z.values).all() and (Z.values >= 0).all()),
        'country_blocks': meta_r['cty'].nunique(),
    }
    # a country code that is also split (CHN with CN1/CN2) must have a zero block to avoid double counting
    for whole, parts in (('CHN', ('CN1', 'CN2')), ('MEX', ('MX1', 'MX2'))):
        if whole in set(meta_r['cty']) and set(parts) & set(meta_r['cty']):
            rmask = (meta_r['cty'] == whole).values
            cmask = (meta_c['cty'] == whole).values
            out[f'{whole}_block_zero'] = float(Z.values[rmask, :].sum() + Z.values[:, cmask].sum()) == 0.0
    return out


# ---------------------------------------------------------------- measures
def flows(Z, meta_r, meta_c, rows_set, cols_set, pair=None):
    r = meta_r['ind'].isin(rows_set).values
    c = meta_c['ind'].isin(cols_set).values
    sub = Z.values[np.ix_(r, c)]
    if pair is None:
        return float(sub.sum())
    er = np.asarray(meta_r['eco'], dtype=object)[r][:, None]
    ec = np.asarray(meta_c['eco'], dtype=object)[c][None, :]
    idr = np.vectorize(is_identified)(er)
    if pair == 'domestic':
        mask = (er == ec) & idr
    elif pair == 'between':
        mask = (er != ec)
    elif pair == 'within_rest':
        mask = (er == ec) & ~idr
    else:
        raise ValueError(pair)
    return float(sub[np.broadcast_to(mask, sub.shape)].sum())


def ratios(fbm, fmb, fmm):
    return {'F_MM': fmm, 'F_MB': fmb, 'F_BM': fbm, 'FBM_over_FMM': fbm / fmm, 'FMB_over_FMM': fmb / fmm,
            'RFI': (fbm + fmb) / fmm, 'AI': (fbm - fmb) / (fbm + fmb) if (fbm + fmb) else np.nan,
            'FBM_over_FMB': fbm / fmb if fmb else np.nan}


def panel_a(Z, meta_r, meta_c, groups, specs):
    M = groups['M']
    fmm = flows(Z, meta_r, meta_c, M, M)
    return pd.DataFrame({k: ratios(flows(Z, meta_r, meta_c, s, M), flows(Z, meta_r, meta_c, M, s), fmm)
                         for k, s in specs.items()})


def panel_b(Z, meta_r, meta_c, groups):
    M, B = groups['M'], groups['B']
    fmm = flows(Z, meta_r, meta_c, M, M)
    fbm_all, fmb_all = flows(Z, meta_r, meta_c, B, M), flows(Z, meta_r, meta_c, M, B)
    out = {}
    for b in B:
        d, r = flows(Z, meta_r, meta_c, [b], M), flows(Z, meta_r, meta_c, M, [b])
        out[b] = {'delivered_to_M': d, 'received_from_M': r, 'share_FBM_pct': 100 * d / fbm_all,
                  'share_FMB_pct': 100 * r / fmb_all, 'contribution_RFI': (d + r) / fmm,
                  'delivered_over_received': d / r if r else np.nan,
                  'AI': (d - r) / (d + r) if (d + r) else np.nan}
    return pd.DataFrame(out)


def panel_c(Z, meta_r, meta_c, groups):
    M = groups['M']
    fmm = flows(Z, meta_r, meta_c, M, M)
    all_ind = sorted(set(meta_r['ind']))
    tot = flows(Z, meta_r, meta_c, all_ind, M)
    return pd.DataFrame({g: {'delivered_to_M': flows(Z, meta_r, meta_c, s, M),
                             'pct_of_FMM': 100 * flows(Z, meta_r, meta_c, s, M) / fmm,
                             'pct_of_all_inputs_of_M': 100 * flows(Z, meta_r, meta_c, s, M) / tot}
                         for g, s in list(groups.items()) + [('All industries', all_ind)]})


def panel_d(Z, meta_r, meta_c, groups):
    all_ind = sorted(set(meta_r['ind']))
    return pd.Series({m: 100 * flows(Z, meta_r, meta_c, groups['B'], [m]) / flows(Z, meta_r, meta_c, all_ind, [m])
                      for m in groups['M']}, name='B_inputs_pct_of_all_inputs')


def panel_e(Z, meta_r, meta_c, groups):
    """User ratio: B inputs of M located in economy e over M inputs of M in e (suppliers anywhere).
    Supplier ratio: deliveries of M in e to B anywhere over deliveries of M in e to M anywhere."""
    M, B = groups['M'], groups['B']
    rM, rB = meta_r['ind'].isin(M).values, meta_r['ind'].isin(B).values
    cM, cB = meta_c['ind'].isin(M).values, meta_c['ind'].isin(B).values
    res = {}
    for e in sorted(set(meta_c['eco'])):
        ce = (meta_c['eco'] == e).values
        re_ = (meta_r['eco'] == e).values
        user = Z.values[np.ix_(rB, cM & ce)].sum() / Z.values[np.ix_(rM, cM & ce)].sum()
        supp = Z.values[np.ix_(rM & re_, cB)].sum() / Z.values[np.ix_(rM & re_, cM)].sum()
        res[e] = {'user_ratio': user, 'supplier_ratio': supp,
                  'FMM_user_weight': Z.values[np.ix_(rM, cM & ce)].sum(), 'identified': is_identified(e)}
    df = pd.DataFrame(res).T
    ident = df[df.identified.astype(bool)]
    summ = {}
    for col in ('user_ratio', 'supplier_ratio'):
        s = ident[col].astype(float)
        summ[col] = {'count': len(s), 'median': s.median(), 'q1': s.quantile(0.25, interpolation='linear'),
                     'q3': s.quantile(0.75, interpolation='linear'), 'min': s.min(), 'argmin': s.idxmin(),
                     'max': s.max(), 'argmax': s.idxmax()}
    return df, pd.DataFrame(summ)


def panel_f(Z, meta_r, meta_c, groups):
    M, B = groups['M'], groups['B']
    out = {}
    for name, (a, b) in {'F_BM': (B, M), 'F_MB': (M, B), 'F_MM': (M, M)}.items():
        tot = flows(Z, meta_r, meta_c, a, b)
        out[name] = {p: 100 * flows(Z, meta_r, meta_c, a, b, pair=p) / tot for p in ('domestic', 'between', 'within_rest')}
        out[name]['total'] = tot
    return pd.DataFrame(out)


def panel_g(Z, meta_r, meta_c, groups, specs, d26, d1718, cols):
    M = groups['M']
    out = {}
    for k in cols:
        s = specs[k]
        row = {}
        for p in ('domestic', 'between'):
            bm, mb = flows(Z, meta_r, meta_c, s, M, pair=p), flows(Z, meta_r, meta_c, M, s, pair=p)
            row[f'AI_{p}'] = (bm - mb) / (bm + mb)
        # economies with negative domestic AI
        neg = 0
        for e in [x for x in sorted(set(meta_r['eco'])) if is_identified(x)]:
            r = (meta_r['eco'] == e).values
            c = (meta_c['eco'] == e).values
            bm = Z.values[np.ix_(meta_r['ind'].isin(s).values & r, meta_c['ind'].isin(M).values & c)].sum()
            mb = Z.values[np.ix_(meta_r['ind'].isin(M).values & r, meta_c['ind'].isin(s).values & c)].sum()
            neg += int((bm + mb) > 0 and (bm - mb) < 0)
        row['economies_negative_domestic_AI'] = neg
        fms = flows(Z, meta_r, meta_c, M, s)
        row['share_FMS_D26_pct'] = 100 * flows(Z, meta_r, meta_c, d26, s) / fms
        row['share_FMS_D17T18_pct'] = 100 * flows(Z, meta_r, meta_c, d1718, s) / fms
        for lab, drop in (('D26', d26), ('D17T18', d1718), ('both', d26 + d1718)):
            M2 = [m for m in M if m not in drop]
            bm, mb = flows(Z, meta_r, meta_c, s, M2), flows(Z, meta_r, meta_c, M2, s)
            row[f'AI_without_{lab}'] = (bm - mb) / (bm + mb)
        out[k] = row
    return pd.DataFrame(out)


def all_panels(Z, meta_r, meta_c, edition):
    inds, groups, specs = classification(edition)
    d26 = ['D26'] if edition == 2018 else ['C26']
    d1718 = ['D17T18'] if edition == 2018 else ['C17_18']
    specs_g = dict(specs)
    specs_g['D64T66'] = ['D64T66'] if edition == 2018 else ['K']
    gcols = ['All six (B)', 'ISIC J', 'D62T63', 'D64T66', 'D69T82']
    e_detail, e_summary = panel_e(Z, meta_r, meta_c, groups)
    return {
        'A': panel_a(Z, meta_r, meta_c, groups, specs),
        'B': panel_b(Z, meta_r, meta_c, groups),
        'C': panel_c(Z, meta_r, meta_c, groups),
        'D': panel_d(Z, meta_r, meta_c, groups),
        'E_summary': e_summary, 'E_detail': e_detail,
        'F': panel_f(Z, meta_r, meta_c, groups),
        'G': panel_g(Z, meta_r, meta_c, groups, specs_g, d26, d1718, gcols),
    }


# ---------------------------------------------------------------- loaders
def load_2018_workbook(path):
    """ICIO2018_2015.xlsx: one sheet, labels in row 1 and column A, intermediate block B2:CQO2485."""
    from openpyxl import load_workbook
    ws = load_workbook(path, read_only=True, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    header = list(rows[0][1:])
    index = [r[0] for r in rows[1:]]
    df = pd.DataFrame([list(r[1:]) for r in rows[1:]], index=index, columns=header)
    return df


def load_2026_csv(path):
    return pd.read_csv(path, index_col=0)


# R3 reproduction targets (Table II and Section 4.3), millions of current USD
R3_TARGETS = {'F_MM': 16173977.02, 'F_MB': 1259256.37, 'F_BM': 2443319.79, 'RFI': 0.2289, 'AI': 0.3198,
              'FBM_over_FMM': 0.1511, 'FMB_over_FMM': 0.0779, 'AI_ISIC_J': -0.2355}
