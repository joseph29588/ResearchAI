---
name: lit-search
description: Busca y organiza literatura científica para un artículo con Undermind (búsqueda profunda, búsqueda semántica, lectura de PDFs) y construye la tabla de evidencia y refs.bib verificados. Usar tras el intake o cuando falte literatura para introducción, método o discusión.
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
5. **Tabla de evidencia** en `projects/<slug>/literature/evidence.md`, una fila por paper: cite key · referencia · país/población · diseño · instrumento/variables · hallazgo clave · limitaciones · nivel de lectura (`texto completo` | `abstract`).
6. **refs.bib** solo con papers verificados (DOI vía `get_paper_info` con `show_doi=true`). Nunca escribas una entrada de memoria.
7. **Detenerse** en el punto de aprobación (b): presenta la tabla y los huecos, y espera el visto bueno.

## Reglas
- Una afirmación en el texto = una fila de la tabla de evidencia.
- Distingue lo leído a texto completo de lo conocido solo por abstract.
- Registra la fecha de cada búsqueda y la cadena usada para poder reportarla (y para PRISMA-S si aplica).
