#!/usr/bin/env python3
"""Importa exportaciones RIS (PsycInfo, Scopus, Web of Science, CINAHL, Embase, etc.) a JSON.

  import_ris.py <archivo.ris> [<otro.ris> ...]  > candidatos.json

Deduplica por DOI (o por título normalizado si no hay DOI) y conserva la base de origen
(el nombre del archivo). Los DOI resultantes deben pasar por openalex.py / crossref.py verify
antes de entrar a refs.bib. No hace ninguna consulta de red.
"""
import json
import re
import sys

MULTI = {"AU", "A1", "KW"}
MAP = {"TI": "titulo", "T1": "titulo", "PY": "anio", "Y1": "anio", "DA": "fecha",
       "JO": "revista", "JF": "revista", "T2": "revista", "JA": "revista", "DO": "doi",
       "AB": "abstract", "N2": "abstract", "VL": "volumen", "IS": "numero", "SP": "pag_ini",
       "EP": "pag_fin", "TY": "tipo", "AN": "id_base", "SN": "issn", "LA": "idioma"}


def parse(path):
    recs, cur = [], {}
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        for line in f:
            m = re.match(r"^([A-Z][A-Z0-9])  - ?(.*)$", line.rstrip("\n"))
            if not m:
                continue
            tag, val = m.group(1), m.group(2).strip()
            if tag == "ER":
                if cur:
                    recs.append(cur)
                cur = {}
            elif tag in MULTI:
                cur.setdefault("autores" if tag != "KW" else "palabras_clave", []).append(val)
            elif tag in MAP and MAP[tag] not in cur:
                cur[MAP[tag]] = val
    for r in recs:
        r["origen"] = path.rsplit("/", 1)[-1]
        if r.get("doi"):
            r["doi"] = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", r["doi"], flags=re.I).lower()
        if r.get("anio"):
            r["anio"] = r["anio"][:4]
    return recs


def main(paths):
    seen, out, dup = {}, [], 0
    for p in paths:
        for r in parse(p):
            key = r.get("doi") or re.sub(r"\W+", "", (r.get("titulo") or "").lower())
            if not key:
                continue
            if key in seen:
                seen[key].setdefault("tambien_en", []).append(r["origen"])
                dup += 1
            else:
                seen[key] = r
                out.append(r)
    print("Registros únicos: %d · duplicados descartados: %d · sin DOI: %d" %
          (len(out), dup, sum(1 for r in out if not r.get("doi"))), file=sys.stderr)
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
