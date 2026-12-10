"""Download every public AQA A-level Computer Science (7517) question paper, mark scheme, examiners' report, insert,
Paper 1 preliminary material and skeleton program, the specimen papers, the NEA guide and the specification into
official-papers/.

AQA's assessment-resources page embeds a JSON list of its files (originalFilename + CDN url).  We keep the
standard-format documents (not the modified/enlarged MQP versions) and save them under clean names:

    AQA-7517-{1|2}-{QP|MS|ER|INS|PM}-{NOV20..JUN25|SPEC|SPEC2}.pdf
    AQA-7517-1-SKEL-{SERIES}.zip      Paper 1 skeleton programs (all languages) as AQA publishes them
    AQA-7517-SPEC.pdf, AQA-7517-NEA.pdf, ...

Note: the school lists the course as "7617D (Python)".  AQA's A-level code is 7517 (7516 is the AS); the D is AQA's
letter for the Python version of the Paper 1 skeleton program (75171D).

Usage: python tools/fetch_aqa.py    (re-runnable: skips files already present)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = "https://www.aqa.org.uk/subjects/computer-science/a-level/computer-science-7517/assessment-resources"
CODE = "7517"
EXTRA = {"AQA-7517-SPEC.pdf": "https://filestore.aqa.org.uk/resources/computing/specifications/AQA-7516-7517-SP-2015.PDF"}
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}
KIND = {"QP": "QP", "MS": "MS", "W-MS": "MS", "WRE": "ER", "INS": "INS", "PM": "PM", "SQP": "QP", "SMS": "MS", "SPM": "PM", "STN": "TN", "TN": "TN"}
OTHER = {"AQA-7517-NEA-GUIDE.PDF": "AQA-7517-NEA.pdf", "AQA-75171D-SSP.PDF": "AQA-7517-1-SKELPY-SPEC.pdf",
         "AQA-75171D-EX-PYTHON.PDF": "AQA-7517-1-EXPY.pdf", "AQA-75171-SSP.ZIP": "AQA-7517-1-SKEL-SPEC.zip"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def clean_name(orig):
    o = orig.upper()
    if o in OTHER:
        return OTHER[o]
    if "MQP" in o:
        return None
    m = re.match(r"AQA-75171-SUPPLEMENTARY-FILES-((?:JUN|NOV)\d\d)\.ZIP$", o)
    if m:
        return f"AQA-7517-1-SKEL-{m.group(1)}.zip"
    m = re.match(r"AQA-7517([12])[A-Z]?-(SQP|SMS|SPM|STN)(-ADD)?\.PDF$", o)
    if m:
        return f"AQA-7517-{m.group(1)}-{KIND[m.group(2)]}-{'SPEC2' if m.group(3) else 'SPEC'}.pdf"
    m = re.match(r"AQA-7517([12])[A-Z]{0,2}-(QP|MS|W-MS|WRE|INS|PM|TN)-((?:JUN|NOV)\d\d)(-CR)?\.PDF$", o)
    if m:
        return f"AQA-7517-{m.group(1)}-{KIND[m.group(2)]}-{m.group(3)}.pdf"
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    html = get(PAGE).decode("utf-8", "replace").replace('\\"', '"')
    rows = {}
    for m in re.finditer(r'"originalFilename":"([^"]+)".{0,600}?"url":"(https://cdn\.sanity\.io/files/[^"]+)"', html):
        name = clean_name(m.group(1))
        if name and name not in rows:
            rows[name] = {"name": name, "orig": m.group(1), "url": m.group(2)}
    for name, url in EXTRA.items():
        rows[name] = {"name": name, "orig": url.rsplit("/", 1)[1], "url": url}
    for r in sorted(rows.values(), key=lambda r: r["name"]):
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 5000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["orig"], e)
            continue
        if not (data.startswith(b"%PDF") or data.startswith(b"PK")):
            print("  ! not a PDF/zip:", r["orig"])
            continue
        with open(path, "wb") as f:
            f.write(data)
        print(f"  {r['name']:36s} {len(data) // 1024:6d} KB  <- {r['orig']}")
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(sorted(rows.values(), key=lambda r: r["name"]), f, indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
