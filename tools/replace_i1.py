"""Ganti paragraf subbab I.1 (sebelum dan sesudah daftar empat kategori) pada Markdown dan docx Bab I.

Masukan: berkas teks dengan paragraf dipisah baris '%%' dan penanda '%%LIST%%' di posisi daftar.
Teks *miring* ditulis sebagai run miring di docx.
Pemakaian: python tools/replace_i1.py TEKS.txt bab1/Bab_I_Draft.md DOCX [DOCX ...]
"""
import copy, re, sys
from docx import Document
from docx.text.paragraph import Paragraph
from docx.text.run import Run
from docx.oxml.ns import qn

src = open(sys.argv[1], encoding="utf-8").read()
pre_txt, post_txt = src.split("%%LIST%%")
split = lambda t: [x.strip() for x in t.split("%%") if x.strip()]
pre, post = split(pre_txt), split(post_txt)

md = sys.argv[2]
s = open(md, encoding="utf-8").read()
a = s.index("## I.1 Latar Belakang\n") + len("## I.1 Latar Belakang\n")
b = s.index("1. *Omission*")
lst_end = s.index("\n\n", s.index("4. *Contextual")) + 2
c = s.index("## I.2 Rumusan Masalah")
s = s[:a] + "\n" + "\n\n".join(pre) + "\n\n" + s[b:lst_end] + "\n\n".join(post) + "\n\n" + s[c:]
open(md, "w", encoding="utf-8").write(s)


def fill(p, text, tmpl_r):
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    for k, part in enumerate(re.split(r"\*([^*]+)\*", text)):
        if part:
            r = copy.deepcopy(tmpl_r)
            for t in r.findall(qn("w:t")):
                r.remove(t)
            p._p.append(r)
            R = Run(r, p)
            R.text = part
            R.italic = True if k % 2 else None


for f in sys.argv[3:]:
    d = Document(f)
    ps = d.paragraphs
    h = next(i for i, p in enumerate(ps) if p.style.name == "Heading 2" and p.text.strip().endswith("Latar Belakang"))
    e = next(i for i, p in enumerate(ps) if i > h and p.style.name == "Heading 2")
    body = ps[h + 1:e]
    li = [i for i, p in enumerate(body) if p._p.pPr is not None and p._p.pPr.numPr is not None]
    before, after = body[:li[0]], body[li[-1] + 1:]
    tmpl_p = copy.deepcopy(before[0]._p)
    tmpl_r = copy.deepcopy(before[0].runs[0]._r)
    for r in tmpl_r.findall(qn("w:rPr")):
        for it in r.findall(qn("w:i")):
            r.remove(it)
    parent = before[0]._parent

    def make(text, anchor, where):
        el = copy.deepcopy(tmpl_p)
        (anchor.addprevious if where == "before" else anchor.addnext)(el)
        fill(Paragraph(el, parent), text, tmpl_r)
        return el

    for t in pre:
        make(t, body[li[0]]._p, "before")
    anc = body[li[-1]]._p
    for t in post:
        anc = make(t, anc, "after")
    for p in before + after:
        p._p.getparent().remove(p._p)
    d.save(f)
    print("diganti:", f, len(pre), "+", len(post), "paragraf")
