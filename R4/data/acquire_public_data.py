"""Run from R4 directory with internet access. No data is bundled by this script."""
import hashlib, json, pathlib, urllib.request, zipfile
root=pathlib.Path(__file__).resolve().parent/"raw"
root.mkdir(exist_ok=True)
sources={
"ai4i2020.zip":"https://archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance+dataset.zip",
"cmapss.zip":"https://phm-datasets.s3.amazonaws.com/NASA/6.+Turbofan+Engine+Degradation+Simulation+Data+Set.zip",
}
manifest=[]
for name,url in sources.items():
    p=root/name
    try:
        urllib.request.urlretrieve(url,p)
        with zipfile.ZipFile(p) as z:
            if z.testzip() is not None: raise ValueError("corrupt archive")
            members=z.namelist()
        manifest.append(dict(file=name,url=url,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,members=members,status="downloaded"))
    except Exception as e:
        manifest.append(dict(file=name,url=url,status="failed",error=str(e)))
(root/"manifest.json").write_text(json.dumps(manifest,indent=2))
print(json.dumps(manifest,indent=2))
# AI4I: synthetic, CC BY 4.0, DOI 10.24432/C5HS5C.
# CMAPSS: simulated engine degradation. Neither dataset measures governance outcomes.
# OECD: acquire official 2026 regular and extended archives from
# https://www.oecd.org/en/data/datasets/inter-country-input-output-tables.html
# Do not infer direct archive URLs or substitute earlier editions silently.
