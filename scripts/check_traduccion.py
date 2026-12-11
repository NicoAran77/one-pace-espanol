#!/usr/bin/env python3
"""Comprueba que traducciones/<id>_es-419.srt calza con subs/<id>_en.srt.

Uso: python -I scripts/check_traduccion.py <id> [<id> ...]
Mismo numero de bloques, mismos tiempos, ningun texto vacio ni en ingles sin traducir.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def blocks(path):
    with open(path, encoding="utf-8-sig") as f:
        raw = f.read().replace("\r", "").strip()
    out = []
    for b in re.split(r"\n\s*\n", raw):
        lines = b.split("\n")
        if len(lines) >= 2 and "-->" in lines[1]:
            out.append((lines[1].strip(), "\n".join(lines[2:]).strip()))
    return out


def check(vid):
    en = os.path.join(ROOT, "subs", f"{vid}_en.srt")
    es = os.path.join(ROOT, "traducciones", f"{vid}_es-419.srt")
    if not os.path.exists(es):
        return f"{vid}: falta {es}"
    a, b = blocks(en), blocks(es)
    if len(a) != len(b):
        return f"{vid}: {len(b)} bloques, el ingles tiene {len(a)}"
    problems = []
    same = 0
    for i, ((ta, xa), (tb, xb)) in enumerate(zip(a, b), 1):
        if ta != tb:
            problems.append(f"bloque {i}: tiempo {tb} != {ta}")
        if not xb or re.fullmatch(r"[?\s.\-_]*", xb) and not re.fullmatch(r"[?\s.\-_]*", xa) or "???" in xb and "???" not in xa:
            problems.append(f"bloque {i}: vacio o con relleno (???)")
        if xa == xb and len(xa) > 12 and re.search(r"\b(the|you|and|what|is|are|I'm|don't)\b", xa, re.I):
            same += 1
    if same > 3:
        problems.append(f"{same} bloques siguen en ingles")
    return f"{vid}: " + ("OK" if not problems else "; ".join(problems[:8]))


if __name__ == "__main__":
    for vid in sys.argv[1:]:
        print(check(vid))
