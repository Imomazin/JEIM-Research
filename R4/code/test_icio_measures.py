"""Tests of icio_measures on a small synthetic matrix with hand-computable answers.

The synthetic values are a test fixture only. They are not OECD data and no result in the
manuscript may be drawn from them.
"""
import numpy as np
import pandas as pd
import icio_measures as im


def fixture_2026():
    # three economies: AAA, CN1 and CN2 (China split), plus a regional aggregate F6_X
    ctys = ['AAA', 'CN1', 'CN2', 'F6_X']
    labels = [f'{c}_{i}' for c in ctys for i in im.IND2026]
    rng = np.random.default_rng(0)
    Z = pd.DataFrame(rng.integers(0, 10, size=(len(labels), len(labels))).astype(float), index=labels, columns=labels)
    Z['AAA_HFCE'] = 1.0   # a final demand column that must be ignored
    Z.loc['VA'] = 5.0     # a value-added row that must be ignored
    return Z


def test_parse_labels_with_underscores():
    assert im.parse_label('F6_X_C17_18', im.IND2026) == ('F6_X', 'C17_18')
    assert im.parse_label('AAA_J62_63', im.IND2026) == ('AAA', 'J62_63')
    assert im.parse_label('AAA_HFCE', im.IND2026) == (None, None)


def test_block_extraction_and_checks():
    Z, mr, mc = im.intermediate_block(fixture_2026(), im.IND2026)
    assert Z.shape == (200, 200)
    chk = im.check_block(Z, mr, mc, 50)
    assert chk['square_and_aligned'] and chk['blocks_complete'] and chk['all_numeric_nonnegative']
    assert set(mr['eco']) == {'AAA', 'CHN', 'F6_X'}
    assert not im.is_identified('F6_X') and im.is_identified('CHN')


def test_flows_match_direct_sums():
    Z, mr, mc = im.intermediate_block(fixture_2026(), im.IND2026)
    _, groups, _ = im.classification(2026)
    M, B = groups['M'], groups['B']
    rows = [l for l in Z.index if im.parse_label(l, im.IND2026)[1] in B]
    cols = [l for l in Z.columns if im.parse_label(l, im.IND2026)[1] in M]
    assert np.isclose(im.flows(Z, mr, mc, B, M), Z.loc[rows, cols].values.sum())
    parts = sum(im.flows(Z, mr, mc, B, M, pair=p) for p in ('domestic', 'between', 'within_rest'))
    assert np.isclose(parts, im.flows(Z, mr, mc, B, M))


def test_ratio_definitions():
    r = im.ratios(fbm=3.0, fmb=1.0, fmm=10.0)
    assert np.isclose(r['RFI'], 0.4) and np.isclose(r['AI'], 0.5)


def test_concordance_groups_cover_all_industries():
    _, groups, specs = im.classification(2026)
    assert sorted(sum(groups.values(), [])) == sorted(im.IND2026)
    assert set(specs['D69T82']) == {'M', 'N'}
    assert len(groups['M']) == 19 and len(im.GROUPS2018['M']) == 16


def test_all_panels_run():
    Z, mr, mc = im.intermediate_block(fixture_2026(), im.IND2026)
    out = im.all_panels(Z, mr, mc, 2026)
    assert np.isclose(out['B'].loc['contribution_RFI'].sum(), out['A'].loc['RFI', 'All six (B)'])
    assert np.isclose(out['B'].loc['share_FBM_pct'].sum(), 100.0)
