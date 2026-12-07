---
name: draft-results-discussion
description: Redacta Resultados y Discusión ligados a las salidas del análisis y a la tabla de evidencia, sin sobreafirmar. Usar después de aprobar los resultados del análisis (punto d).
---

# Resultados y Discusión

## Entradas
`analysis/output/` (tablas, figuras y `resultados.json`), `analysis/plan.md`, `literature/evidence.md` aprobada, `refs.bib`, `status.md`.
Si el punto de aprobación (d) no está marcado en `status.md`, detente.

## Resultados (`drafts/03_resultados.md`)
- Orden: participantes → descriptivos → resultados por objetivo, siguiendo el orden de `plan.md`.
- **Cada cifra viene de `resultados.json` o de una tabla de `output/`.** En archivos `.qmd` usa código en línea para insertarlas; en Markdown simple, copia la cifra y anota su fuente entre comentarios. No recalcules ni redondees a mano.
- Reporta lo planeado completo, incluidos resultados no favorables. Tamaños de efecto e intervalos de confianza, no solo valores p.
- Tablas y figuras: titúlalas de forma autosuficiente y refiere cada una en el texto.
- Sin interpretación en esta sección.

## Discusión (`drafts/04_discusion.md`)
1. Hallazgos principales (sin repetir toda la sección anterior).
2. Comparación con la literatura: solo con filas de la tabla de evidencia. Reconoce cuando un estudio difiere y evalúa por qué (población, método, instrumento).
3. Implicaciones para la práctica o la investigación, proporcionales a la evidencia.
4. **Limitaciones** reales y específicas (diseño, muestra, captura, propiedades no evaluadas como test–retest o invariancia), no una lista genérica.
5. Conclusión alineada con el objetivo.

## Reglas
- Prohibido: "demuestra", "confirma" o causalidad si el diseño es transversal; usa "sugiere", "es consistente con".
- Una afirmación comparativa = una cita `[@clave]` verificada. Si no hay, `[SIN CITA]`.
- No introduzcas resultados nuevos en la Discusión.
- Lista al final `[VERIFICAR]` y `[SIN CITA]` pendientes.
