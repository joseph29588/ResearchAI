#!/usr/bin/env python3
"""Cliente mínimo de OpenAlex para ResearchAI (solo biblioteca estándar).

Subcomandos (salida JSON a stdout; la consulta se registra en stderr):
  verify <doi> [<doi> ...]          Verifica DOI: existe, título, año, retractado, OA.
  search "<texto>" [--from-year N] [--to-year N] [--type article] [--lang es]
                   [--limit 25]    Búsqueda por título/abstract.
  cited-by <doi|W-id> [--limit 25] Quién cita a este trabajo (snowballing hacia adelante).
  refs <doi|W-id>                  Obras que este trabajo cita (hacia atrás).

Correo opcional para el "polite pool": variable de entorno OPENALEX_MAILTO
(no se escribe en el repositorio). Clave opcional: OPENALEX_API_KEY.
"""
import argparse
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api.openalex.org"
FIELDS = ("id,doi,display_name,publication_year,type,language,is_retracted,"
          "cited_by_count,primary_location,open_access,authorships,abstract_inverted_index")


def _get(path, params=None):
    params = dict(params or {})
    if os.environ.get("OPENALEX_MAILTO"):
        params["mailto"] = os.environ["OPENALEX_MAILTO"]
    if os.environ.get("OPENALEX_API_KEY"):
        params["api_key"] = os.environ["OPENALEX_API_KEY"]
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    shown = url.split("&mailto=")[0].split("&api_key=")[0]
    print("[%s] GET %s" % (datetime.date.today().isoformat(), shown), file=sys.stderr)
    req = urllib.request.Request(url, headers={"User-Agent": "ResearchAI-litsearch/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise SystemExit("Error HTTP %s en OpenAlex" % e.code)
    except urllib.error.URLError as e:
        raise SystemExit("No se pudo conectar a OpenAlex: %s" % e.reason)


def _norm_doi(d):
    d = d.strip()
    for p in ("https://doi.org/", "http://doi.org/", "doi:"):
        if d.lower().startswith(p):
            d = d[len(p):]
    return d


def _ident(x):
    x = x.strip()
    if x.upper().startswith("W") and x[1:].isdigit():
        return x.upper()
    return "doi:https://doi.org/" + _norm_doi(x)


def _abstract(inv):
    if not inv:
        return None
    pos = {}
    for w, idxs in inv.items():
        for i in idxs:
            pos[i] = w
    return " ".join(pos[i] for i in sorted(pos))


def _slim(w):
    loc = w.get("primary_location") or {}
    src = (loc.get("source") or {}).get("display_name")
    oa = w.get("open_access") or {}
    return {
        "openalex_id": w.get("id"),
        "doi": w.get("doi"),
        "titulo": w.get("display_name"),
        "anio": w.get("publication_year"),
        "tipo": w.get("type"),
        "idioma": w.get("language"),
        "revista": src,
        "autores": [a["author"]["display_name"] for a in (w.get("authorships") or [])[:6]],
        "retractado": w.get("is_retracted"),
        "citado_por": w.get("cited_by_count"),
        "oa": oa.get("is_oa"),
        "oa_url": oa.get("oa_url"),
        "abstract": _abstract(w.get("abstract_inverted_index")),
    }


def cmd_verify(a):
    out = []
    for d in a.dois:
        w = _get("/works/" + urllib.parse.quote(_ident(d), safe=":/"), {"select": FIELDS})
        if w is None:
            out.append({"doi_consultado": d, "verificado": False, "motivo": "no encontrado en OpenAlex"})
        else:
            r = _slim(w)
            r["doi_consultado"] = d
            r["verificado"] = True
            out.append(r)
    print(json.dumps(out, ensure_ascii=False, indent=2))


def cmd_search(a):
    flt = []
    if a.from_year:
        flt.append("from_publication_date:%s-01-01" % a.from_year)
    if a.to_year:
        flt.append("to_publication_date:%s-12-31" % a.to_year)
    if a.type:
        flt.append("type:" + a.type)
    if a.lang:
        flt.append("language:" + a.lang)
    p = {"search": a.query, "per-page": a.limit, "select": FIELDS}
    if flt:
        p["filter"] = ",".join(flt)
    data = _get("/works", p)
    print(json.dumps({"total": data["meta"]["count"], "resultados": [_slim(w) for w in data["results"]]},
                     ensure_ascii=False, indent=2))


def cmd_cited_by(a):
    w = _get("/works/" + urllib.parse.quote(_ident(a.work), safe=":/"), {"select": "id"})
    if w is None:
        raise SystemExit("Obra no encontrada")
    wid = w["id"].rsplit("/", 1)[-1]
    data = _get("/works", {"filter": "cites:" + wid, "per-page": a.limit, "select": FIELDS,
                           "sort": "cited_by_count:desc"})
    print(json.dumps({"total": data["meta"]["count"], "resultados": [_slim(x) for x in data["results"]]},
                     ensure_ascii=False, indent=2))


def cmd_refs(a):
    w = _get("/works/" + urllib.parse.quote(_ident(a.work), safe=":/"), {"select": "id,referenced_works"})
    if w is None:
        raise SystemExit("Obra no encontrada")
    ids = [x.rsplit("/", 1)[-1] for x in w.get("referenced_works", [])]
    res = []
    for i in range(0, len(ids), 50):
        data = _get("/works", {"filter": "openalex:" + "|".join(ids[i:i + 50]), "per-page": 50, "select": FIELDS})
        res += [_slim(x) for x in data["results"]]
    print(json.dumps({"total": len(ids), "resultados": res}, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("verify"); v.add_argument("dois", nargs="+"); v.set_defaults(f=cmd_verify)
    s = sub.add_parser("search"); s.add_argument("query")
    s.add_argument("--from-year"); s.add_argument("--to-year"); s.add_argument("--type")
    s.add_argument("--lang"); s.add_argument("--limit", type=int, default=25); s.set_defaults(f=cmd_search)
    c = sub.add_parser("cited-by"); c.add_argument("work"); c.add_argument("--limit", type=int, default=25)
    c.set_defaults(f=cmd_cited_by)
    r = sub.add_parser("refs"); r.add_argument("work"); r.set_defaults(f=cmd_refs)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
