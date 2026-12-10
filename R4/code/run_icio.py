"""Run the ICIO reproduction (2018 edition, 2015) and the harmonised 2026-edition comparison.

Usage:
    python run_icio.py --icio2018 PATH/ICIO2018_2015.xlsx
    python run_icio.py --zip2026 PATH/2015-2019_SML.zip --zip2026 PATH/2020-2024_SML.zip
Outputs go to R4/outputs/icio/. Nothing is written for inputs that are absent.
"""
import argparse, hashlib, json, pathlib, re, zipfile
import pandas as pd
import icio_measures as im

OUT = pathlib.Path(__file__).resolve().parents[1] / 'outputs' / 'icio'
SHA2018 = '3edd4e352f2e7b981489669609d664b61c00d16aeb8c1d514b3510648743adeb'
YEARS = [2015, 2019, 2020, 2022, 2024]


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def write(panels, tag):
    OUT.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(OUT / f'{tag}.xlsx') as xw:
        for k, v in panels.items():
            v.to_excel(xw, sheet_name=k[:31])


def run2018(path):
    digest = sha256(path)
    df = im.load_2018_workbook(path)
    Z, mr, mc = im.intermediate_block(df, im.IND2018)
    checks = im.check_block(Z, mr, mc, 36)
    panels = im.all_panels(Z, mr, mc, 2018)
    a = panels['A']
    got = {'F_MM': a.loc['F_MM', 'All six (B)'], 'F_MB': a.loc['F_MB', 'All six (B)'],
           'F_BM': a.loc['F_BM', 'All six (B)'], 'RFI': a.loc['RFI', 'All six (B)'],
           'AI': a.loc['AI', 'All six (B)'], 'FBM_over_FMM': a.loc['FBM_over_FMM', 'All six (B)'],
           'FMB_over_FMM': a.loc['FMB_over_FMM', 'All six (B)'], 'AI_ISIC_J': a.loc['AI', 'ISIC J']}
    tol = {k: (0.005 if k.startswith('F_') else 0.00005) for k in got}
    repro = {k: {'target': im.R3_TARGETS[k], 'reproduced': float(got[k]),
                 'match': abs(float(got[k]) - im.R3_TARGETS[k]) <= tol[k]} for k in got}
    write(panels, 'reproduction ICIO2018 year2015')
    json.dump({'sha256': digest, 'sha256_matches_R3': digest == SHA2018, 'checks': checks,
               'reproduction': repro}, open(OUT / 'reproduction-ICIO2018.json', 'w'), indent=1, default=str)
    print(json.dumps(repro, indent=1))


def run2026(zips):
    manifest = {}
    for zp in zips:
        manifest[zp] = {'sha256': sha256(zp), 'members': zipfile.ZipFile(zp).namelist()}
        z = zipfile.ZipFile(zp)
        for name in z.namelist():
            m = re.search(r'(19|20)\d{2}', name)
            if not m or not name.lower().endswith('.csv') or int(m.group(0)) not in YEARS:
                continue
            df = pd.read_csv(z.open(name), index_col=0)
            Z, mr, mc = im.intermediate_block(df, im.IND2026)
            panels = im.all_panels(Z, mr, mc, 2026)
            panels['checks'] = pd.Series(im.check_block(Z, mr, mc, 50)).to_frame('value')
            write(panels, f'ICIO2026 year{m.group(0)}')
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump(manifest, open(OUT / 'ICIO2026-manifest.json', 'w'), indent=1)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--icio2018')
    p.add_argument('--zip2026', action='append', default=[])
    a = p.parse_args()
    if a.icio2018:
        run2018(a.icio2018)
    if a.zip2026:
        run2026(a.zip2026)
