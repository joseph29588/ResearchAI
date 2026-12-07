---
name: intake
description: Inicia un artículo científico nuevo. Entrevista al investigador sobre qué material ya existe por sección (literatura, introducción, método, datos, análisis, resultados, discusión), crea la carpeta del proyecto y el status.md, e ingiere el material existente. Usar al empezar un artículo o al retomar uno sin status.md.
---

# Intake de proyecto

## Pasos
1. **Nombre del proyecto.** Pide un slug corto (`projects/<slug>/`). Si ya existe con `status.md`, léelo y pregunta solo qué cambió.
2. **Datos generales.** Pregunta pregunta de investigación, hipótesis u objetivos, revista objetivo, estilo de citas (APA 7 o Vancouver), idioma(s) del manuscrito (¿también inglés?), lenguaje de análisis (R o Python) y fecha límite. Acepta "no sé" y márcalo `[DECISIÓN]`.
   Pregunta también por **ética y datos personales**: ¿hay dictamen de comité de ética o exención?, ¿consentimiento informado?, ¿la base trae nombres, domicilios u otros identificadores? Si los trae, pide una copia desidentificada antes de continuar.
3. **Inventario por sección.** Con una sola pregunta de opción múltiple por sección (o agrupadas), pide uno de: `listo`, `borrador/ideas`, `parcial`, `no tengo`, y la ruta del material si existe.
4. **Crear estructura.** Copia `templates/status.md` a `projects/<slug>/status.md`, rellénalo, y crea `literature/`, `data/`, `analysis/`, `drafts/` y un `refs.bib` vacío. Copia `templates/manuscript/` a `projects/<slug>/manuscript/` (Quarto, estilos APA 7 y Vancouver/NLM, glosario) y ajusta `csl:` en `_quarto.yml` según el estilo elegido.
5. **Ingerir el material.**
   - Artículos descargados (PDF) → resume cada uno en `literature/evidence.md` (cita, objetivo, método, hallazgo clave, limitaciones). No inventes metadatos: verifica DOI/título con Undermind (`lookup_papers_by_metadata`).
   - Datos → inspecciona estructura (columnas, tipos, faltantes, tamaño) sin modificar el original y **sin leer columnas identificables**; guarda un diccionario de datos en `data/README.md`.
   - Cuestionario o instrumento → léelo completo y escribe `data/instrumento/inventario-items.md`: apartados, número de ítems, formato de respuesta, puntuación, fuente declarada de cada apartado y cualquier problema aparente (ítems inversos, formato de captura). No des por buena una "validación" que el documento no demuestre.
   - Análisis previos → localiza scripts/salidas, comprueba que se pueden reproducir y anota discrepancias.
   - Borradores/ideas → cópialos a `drafts/` conservando la voz del autor y lista los huecos.
6. **Plan por modo.** Para cada sección con estado `no tengo` o `parcial`, propón la skill que la cubre (`lit-search`, `analyze-data`, `draft-intro`, `draft-methods`, `draft-results-discussion`). Para `listo`, solo revisar coherencia.
7. **Detenerse.** Presenta un resumen corto (qué hay, qué falta, siguiente paso recomendado) y espera aprobación antes de ejecutar la primera etapa.

## Reglas
- No modifiques archivos originales del usuario; trabaja sobre copias.
- No cites ni resumas un artículo que no hayas podido leer; márcalo `[VERIFICAR]`.
- Si el investigador tiene poco tiempo, ofrece el camino mínimo: empieza por la etapa que más lo frena (normalmente análisis o literatura).
