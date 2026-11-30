"""Ganti potongan teks di Markdown dan di paragraf docx tanpa merusak format paragraf lain.

Spesifikasi berupa berkas JSON: daftar {"old": ..., "new": ...}. Teks *miring* ditulis dengan
penanda Markdown. Pada docx, potongan dicari menurut teks polos (penanda dibuang); hanya run yang
bertumpang tindih dengan potongan itu yang diganti. Run di luar potongan, termasuk run tanpa teks
(penanda halaman, bookmark), tidak disentuh. Huruf miring bagian lama di luar potongan dipertahankan.

Setiap potongan harus muncul tepat sekali di Markdown (bila Markdown diberikan) dan tepat sekali
di setiap docx; bila tidak, skrip berhenti tanpa menyimpan apa pun.

Pemakaian:
    python tools/replace_paragraphs.py SPEC.json --md bab1/Bab_I_Draft.md --docx A.docx B.docx
    python tools/replace_paragraphs.py SPEC.json --docx A.docx          (docx saja)
"""
import argparse
import copy
import json
import re
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.text.run import Run

plain = lambda s: s.replace("*", "")


def iter_paragraphs(doc):
    yield from doc.paragraphs
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                yield from cell.paragraphs


def segments(md):
    """'a *b* c' -> [('a ', False), ('b', True), (' c', False)]"""
    out = []
    for k, part in enumerate(re.split(r"\*([^*]+)\*", md)):
        if part:
            out.append((part, bool(k % 2)))
    return out


def replace_in_paragraph(p, old_plain, new_md):
    runs = [r for r in p.runs]
    texts = [r.text for r in runs]
    full = "".join(texts)
    i = full.find(old_plain)
    if i < 0:
        return False
    j = i + len(old_plain)
    # run yang bertumpang tindih dengan [i, j)
    pos, hit = 0, []
    for k, t in enumerate(texts):
        a, b = pos, pos + len(t)
        if t and a < j and b > i:
            hit.append(k)
        pos = b
    first, last = hit[0], hit[-1]
    start_first = sum(len(t) for t in texts[:first])
    start_last = sum(len(t) for t in texts[:last])
    pre = texts[first][: i - start_first]
    post = texts[last][j - start_last:]
    segs = []
    if pre:
        segs.append((pre, bool(runs[first].italic)))
    segs += segments(new_md)
    if post:
        segs.append((post, bool(runs[last].italic)))
    tmpl = copy.deepcopy(runs[first]._r)
    for t in tmpl.findall(qn("w:t")) + tmpl.findall(qn("w:tab")):
        tmpl.remove(t)
    rpr = tmpl.find(qn("w:rPr"))
    if rpr is not None:
        for it in rpr.findall(qn("w:i")) + rpr.findall(qn("w:iCs")):
            rpr.remove(it)
    anchor = runs[first]._r
    for text, ital in segs:
        el = copy.deepcopy(tmpl)
        anchor.addprevious(el)
        R = Run(el, p)
        R.text = text
        R.italic = True if ital else None
    for k in range(first, last + 1):
        el = runs[k]._r
        el.getparent().remove(el)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", type=Path)
    ap.add_argument("--md", type=Path)
    ap.add_argument("--docx", type=Path, nargs="*", default=[])
    ap.add_argument("--all", action="store_true",
                    help="ganti di setiap paragraf docx yang memuat potongan (minimal satu)")
    a = ap.parse_args()
    spec = json.loads(a.spec.read_text(encoding="utf-8"))

    md_text = a.md.read_text(encoding="utf-8") if a.md else None
    if md_text is not None:
        for e in spec:
            n = md_text.count(e["old"])
            if n != 1:
                raise SystemExit(f"Markdown: {n} kemunculan untuk: {e['old'][:70]}")
            md_text = md_text.replace(e["old"], e["new"])

    docs = []
    for f in a.docx:
        d = Document(str(f))
        for e in spec:
            op = plain(e["old"])
            cands = [p for p in iter_paragraphs(d) if op in "".join(r.text for r in p.runs)]
            if len(cands) == 0 or (len(cands) > 1 and not a.all):
                raise SystemExit(f"{f.name}: {len(cands)} paragraf untuk: {op[:70]}")
            for p in cands:
                assert replace_in_paragraph(p, op, e["new"])
            print(f"  {f.name}: {len(cands)} paragraf  {op[:50]}")
        docs.append((f, d))

    if md_text is not None:
        a.md.write_text(md_text, encoding="utf-8")
        print("diperbarui:", a.md)
    for f, d in docs:
        d.save(str(f))
        print("diperbarui:", f, f"({len(spec)} potongan)")


if __name__ == "__main__":
    main()
