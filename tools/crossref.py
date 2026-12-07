#!/usr/bin/env python3
"""Verificación de DOI y metadatos con Crossref (solo stdlib).

  crossref.py verify <doi> [<doi> ...]   Existe, título, año, revista, autores,
                                          y avisos de retractación/corrección (updated-by).
  crossref.py bibtex <doi>               Entrada BibTeX oficial (content negotiation), para refs.bib.

Correo opcional (polite pool): variable de entorno CROSSREF_MAILTO.
"""
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api.crossref.org"


def _norm(d):
    d = d.strip()
    for p in ("https://doi.org/", "http://doi.org/", "doi:"):
        if d.lower().startswith(p):
            d = d[len(p):]
    return d


def _open(url, headers=None):
    print("[%s] GET %s" % (datetime.date.today().isoformat(), url), file=sys.stderr)
    h = {"User-Agent": "ResearchAI-litsearch/1.0"}
    h.update(headers or {})
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
            return r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise SystemExit("Error HTTP %s en Crossref" % e.code)
    except urllib.error.URLError as e:
        raise SystemExit("No se pudo conectar: %s" % e.reason)


def _mailto():
    m = os.environ.get("CROSSREF_MAILTO")
    return "?mailto=" + urllib.parse.quote(m) if m else ""


def verify(dois):
    out = []
    for d in dois:
        d = _norm(d)
        raw = _open(BASE + "/works/" + urllib.parse.quote(d, safe="/") + _mailto())
        if raw is None:
            out.append({"doi_consultado": d, "verificado": False, "motivo": "no encontrado en Crossref"})
            continue
        m = json.loads(raw)["message"]
        date = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
        upd = [{"tipo": u.get("type"), "doi": u.get("DOI")} for u in m.get("updated-by", [])]
        out.append({
            "doi_consultado": d, "verificado": True, "doi": m.get("DOI"),
            "titulo": (m.get("title") or [None])[0], "anio": date, "tipo": m.get("type"),
            "revista": (m.get("container-title") or [None])[0],
            "autores": ["%s %s" % (a.get("given", ""), a.get("family", "")) for a in m.get("author", [])[:6]],
            "avisos_editoriales": upd,
            "posible_retractacion": any("retract" in (u["tipo"] or "") for u in upd),
        })
    print(json.dumps(out, ensure_ascii=False, indent=2))


def bibtex(d):
    raw = _open("https://doi.org/" + urllib.parse.quote(_norm(d), safe="/"),
                {"Accept": "application/x-bibtex"})
    if raw is None:
        raise SystemExit("DOI no resuelve")
    print(raw)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("verify", "bibtex"):
        raise SystemExit(__doc__)
    verify(sys.argv[2:]) if sys.argv[1] == "verify" else bibtex(sys.argv[2])
