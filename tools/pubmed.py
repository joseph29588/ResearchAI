#!/usr/bin/env python3
"""PubMed (NCBI E-utilities) y Europe PMC (solo stdlib). Salida JSON; consulta en stderr.

  pubmed.py pubmed "<consulta>" [--from-year N] [--to-year N] [--limit 25]
        Sintaxis PubMed: "depression"[MeSH Terms] AND adolescent[tiab] ...
  pubmed.py epmc "<consulta>" [--limit 25]
        Europe PMC (incluye preprints y texto completo OA). Sintaxis: TITLE_ABS:"...".
  pubmed.py fetch <pmid> [<pmid> ...]
        Registros completos (abstract, MeSH, tipo de publicación, DOI).

Opcionales: NCBI_API_KEY (más cuota), NCBI_MAILTO / EPMC no requiere clave.
"""
import argparse
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"


def _get(url, params):
    if url.startswith(EU):
        if os.environ.get("NCBI_API_KEY"):
            params["api_key"] = os.environ["NCBI_API_KEY"]
        if os.environ.get("NCBI_MAILTO"):
            params["email"] = os.environ["NCBI_MAILTO"]
        params["tool"] = "ResearchAI"
    full = url + "?" + urllib.parse.urlencode(params)
    shown = full.split("&api_key=")[0].split("&email=")[0]
    print("[%s] GET %s" % (datetime.date.today().isoformat(), shown), file=sys.stderr)
    req = urllib.request.Request(full, headers={"User-Agent": "ResearchAI-litsearch/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        raise SystemExit("Error HTTP %s" % e.code)
    except urllib.error.URLError as e:
        raise SystemExit("No se pudo conectar: %s" % e.reason)


def _txt(el):
    return "".join(el.itertext()).strip() if el is not None else None


def fetch(pmids):
    xml = _get(EU + "efetch.fcgi", {"db": "pubmed", "id": ",".join(pmids), "retmode": "xml"})
    root = ET.fromstring(xml)
    out = []
    for art in root.findall(".//PubmedArticle"):
        mc = art.find("MedlineCitation")
        a = mc.find("Article")
        doi = None
        for i in art.findall(".//ArticleId"):
            if i.get("IdType") == "doi":
                doi = i.text
        year = _txt(a.find(".//Journal/JournalIssue/PubDate/Year")) or \
            (_txt(a.find(".//Journal/JournalIssue/PubDate/MedlineDate")) or "")[:4]
        abstract = " ".join(
            ((t.get("Label") + ": ") if t.get("Label") else "") + (_txt(t) or "")
            for t in a.findall(".//Abstract/AbstractText"))
        out.append({
            "pmid": _txt(mc.find("PMID")), "doi": doi, "titulo": _txt(a.find("ArticleTitle")),
            "anio": year, "revista": _txt(a.find("Journal/Title")),
            "autores": ["%s %s" % (_txt(x.find("ForeName")) or "", _txt(x.find("LastName")) or "")
                        for x in a.findall(".//Author")[:6]],
            "tipo_publicacion": [_txt(p) for p in a.findall(".//PublicationType")],
            "mesh": [_txt(m.find("DescriptorName")) for m in mc.findall(".//MeshHeading")],
            "abstract": abstract or None,
            "retractado": any("Retracted" in (_txt(p) or "") for p in a.findall(".//PublicationType")),
        })
    return out


def cmd_pubmed(a):
    p = {"db": "pubmed", "term": a.query, "retmax": a.limit, "retmode": "json", "sort": "relevance"}
    if a.from_year or a.to_year:
        p.update({"datetype": "pdat", "mindate": a.from_year or "1900", "maxdate": a.to_year or "3000"})
    res = json.loads(_get(EU + "esearch.fcgi", p))["esearchresult"]
    ids = res.get("idlist", [])
    print(json.dumps({"total": int(res.get("count", 0)),
                      "consulta_traducida": res.get("querytranslation"),
                      "resultados": fetch(ids) if ids else []}, ensure_ascii=False, indent=2))


def cmd_epmc(a):
    d = json.loads(_get(EPMC, {"query": a.query, "format": "json", "resultType": "core",
                               "pageSize": a.limit}))
    res = []
    for r in d.get("resultList", {}).get("result", []):
        res.append({"fuente": r.get("source"), "id": r.get("id"), "pmid": r.get("pmid"),
                    "doi": r.get("doi"), "titulo": r.get("title"), "anio": r.get("pubYear"),
                    "revista": (r.get("journalInfo") or {}).get("journal", {}).get("title"),
                    "autores": r.get("authorString"), "oa": r.get("isOpenAccess"),
                    "tipo": r.get("pubType"), "abstract": r.get("abstractText")})
    print(json.dumps({"total": d.get("hitCount"), "resultados": res}, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pubmed"); p.add_argument("query"); p.add_argument("--from-year")
    p.add_argument("--to-year"); p.add_argument("--limit", type=int, default=25); p.set_defaults(f=cmd_pubmed)
    e = sub.add_parser("epmc"); e.add_argument("query"); e.add_argument("--limit", type=int, default=25)
    e.set_defaults(f=cmd_epmc)
    f = sub.add_parser("fetch"); f.add_argument("pmids", nargs="+")
    f.set_defaults(f=lambda a: print(json.dumps(fetch(a.pmids), ensure_ascii=False, indent=2)))
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
