---
name: lit-search
description: Busca y organiza literatura científica para un artículo con Undermind (búsqueda profunda, búsqueda semántica, lectura de PDFs) y busca también en OpenAlex, PubMed/Europe PMC y exportaciones RIS de las bases de la universidad, verifica DOI/retractaciones con OpenAlex y Crossref, y construye la tabla de evidencia y refs.bib verificados. Usar tras el intake o cuando falte literatura para introducción, método o discusión.
---

# Búsqueda de literatura

## Antes de empezar
1. Lee `projects/<slug>/status.md` (pregunta, objetivos, estilo de citas).
2. Llama `get_orientation` y `list_workspaces` de Undermind. **Confirma con el investigador** qué cuenta está conectada y en qué workspace guardar; no mezcles proyectos distintos en el mismo workspace ni crees workspaces sin su visto bueno.

## Pasos
1. **Preguntas de búsqueda.** Descompón el tema en 3-5 bloques (p. ej. escalas existentes, métodos psicométricos, población/contexto, intervenciones). Muestra los bloques al investigador.
2. **Exploración rápida** con `search_papers` (semántica, con `sample_abstract` redactado como texto de un artículo real). Itera 2-3 veces para afinar.
3. **Búsqueda profunda** con `launch_deep_search` por bloque clave. El `goal` debe ser autocontenido: qué se quiere entender y para qué artículo. Revisa con `inspect_deep_searches`.
4. **Lectura selectiva** con `read_pdfs` solo de los papers centrales (método, ítems, resultados psicométricos, cifras exactas). Para los que no tengan PDF, usa `suggest_pdf_uploads` o trabaja solo con abstract y márcalo `[VERIFICAR]`.
5. **Tabla de evidencia** en `projects/<slug>/literature/evidence.md`, una fila por paper: cite key · referencia · país/población · diseño · instrumento/variables · hallazgo clave · limitaciones · nivel de lectura (`texto completo` | `abstract`) · verificado en OpenAlex (`sí` | `no`) · retractado (`no` | `sí`).
6. **Fuentes complementarias gratuitas** (scripts en `tools/`, solo stdlib; cada uno imprime en stderr la URL de consulta, que se guarda en `literature/busquedas.md`):
   - **OpenAlex como base de búsqueda** (no solo verificación): `python3 tools/openalex.py search "<texto>" --from-year N --lang es --limit 50`; *snowballing* con `cited-by <doi>` y `refs <doi>` sobre los papers centrales. Cobertura amplia y en español/SciELO.
   - **PubMed** (salud; MeSH): `python3 tools/pubmed.py pubmed '"depression"[MeSH Terms] AND scale[tiab]' --from-year N`. **Europe PMC** (preprints y OA): `python3 tools/pubmed.py epmc 'TITLE_ABS:"..."'`. Detalle por PMID: `pubmed.py fetch <pmid>`.
   - **Bases de la universidad** (PsycInfo, Scopus, Web of Science, CINAHL, Embase, etc.): el investigador busca en el portal institucional y exporta en **RIS**; luego `python3 tools/import_ris.py a.ris b.ris > literature/candidatos.json` (deduplica por DOI/título y conserva el origen). **Nunca pidas, guardes ni uses credenciales del portal**, ni automatices el acceso: las licencias prohíben la extracción automatizada.
   - Correos opcionales para las colas prioritarias (variables de entorno, nunca en archivos del proyecto; pregunta al investigador): `OPENALEX_MAILTO`, `CROSSREF_MAILTO`, `NCBI_MAILTO`; `NCBI_API_KEY` opcional.
   - Todo candidato nuevo (de cualquier fuente) pasa por los pasos 4, 5, 7 y 8. Registra por fuente: cadena, fecha, filtros y n.º de resultados (PRISMA-S).
7. **Verificación cruzada de DOI** antes de `refs.bib`: `python3 tools/openalex.py verify <doi>...` **y** `python3 tools/crossref.py verify <doi>...`.
   - `verificado: false` en alguno → no entra a `refs.bib`; marca `[VERIFICAR]` y revisa en doi.org.
   - `retractado: true` (OpenAlex) o `posible_retractacion: true` / avisos editoriales (Crossref) → **no citar**; avisa al investigador.
   - Si título/año/autores difieren entre fuentes, repórtalo y resuélvelo con el investigador.
   - `oa_url` (OpenAlex) sirve como PDF alternativo para `read_pdfs`. BibTeX oficial: `crossref.py bibtex <doi>`.
8. **refs.bib** solo con papers verificados (DOI vía `get_paper_info` con `show_doi=true` **y** el paso 7). Nunca escribas una entrada de memoria.
9. **Detenerse** en el punto de aprobación (b): presenta la tabla y los huecos, y espera el visto bueno.

## Reglas
- Una afirmación en el texto = una fila de la tabla de evidencia.
- Distingue lo leído a texto completo de lo conocido solo por abstract.
- Registra la fecha de cada búsqueda y la cadena usada para poder reportarla (y para PRISMA-S si aplica). Guarda las URL de consulta que `openalex.py` imprime en stderr en `literature/busquedas.md`.
