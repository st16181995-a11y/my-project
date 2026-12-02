#!/usr/bin/env python3
"""boki3/*.md と quiz_data.py から index.html を組み立てる。

使い方: python3 boki3/app/build.py
"""
import json
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(here))
import quiz_data as qd  # noqa: E402

lessons = []
for i, (fname, tag, title, sub) in enumerate(qd.LESSONS):
    md = (root / fname).read_text(encoding="utf-8")
    lessons.append({"id": i, "tag": tag, "title": title, "sub": sub, "md": md})

quiz = {
    "entries": [{"l": l, "q": q, "d": d, "c": c, "n": n} for (l, q, d, c, n) in qd.ENTRIES],
    "tf": [{"l": l, "q": q, "a": a, "n": n} for (l, q, a, n) in qd.TF],
    "groups": [{"a": a, "g": g} for (a, g) in qd.GROUPS],
}


def dump(obj):
    # </script> の誤終了を防ぐ
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


html = (here / "template.html").read_text(encoding="utf-8")
html = html.replace("__LESSONS__", dump(lessons)).replace("__QUIZ__", dump(quiz))
(here / "index.html").write_text(html, encoding="utf-8")
print("wrote", here / "index.html", len(html), "bytes")
