---
name: draft-intro
description: Redacta la introducción de un artículo científico en formato de embudo (contexto, problema, vacío, objetivo) usando solo evidencia de la tabla de evidencia aprobada. Integra borradores o ideas previas del investigador. Usar cuando la sección Introducción esté en `no tengo`, `parcial` o `borrador/ideas`.
---

# Introducción

## Entradas
- `status.md` (pregunta, objetivos, revista, estilo de citas, idioma, límite de palabras si lo hay).
- `literature/evidence.md` **aprobada** y `refs.bib`.
- Borradores o ideas del investigador en `drafts/` (tienen prioridad: respeta su voz y su estructura).

Si la tabla de evidencia no está aprobada, detente y pídela.

## Estructura (4–6 párrafos, ajusta al límite de la revista)
1. **Contexto y magnitud del problema:** cifras con encuesta, año y definición juntos.
2. **Lo que se sabe y cómo se ha medido:** instrumentos y estudios previos relevantes.
3. **Vacío:** qué falta, demostrado con la evidencia (no con "pocos estudios" sin respaldo).
4. **Justificación y objetivo:** pregunta u objetivo alineados con `status.md`.

## Reglas
- Cada afirmación con respaldo lleva `[@clave]` de `refs.bib`. Si no hay fuente verificada: `[SIN CITA]`.
- Cifras solo de filas de la tabla con lectura `texto`, o marcadas `[VERIFICAR]` si vienen de abstract.
- No afirmes que "no existe ninguna escala" sin una búsqueda que lo sustente; usa "no identificamos" y cita la estrategia de búsqueda.
- Distingue constructos: no mezcles conocimiento, actitud, práctica, alfabetización en salud y autoeficacia.
- Escribe en `drafts/01_introduccion.md` (o directamente en `manuscript/` si el investigador lo prefiere). Lista al final los `[SIN CITA]` y `[VERIFICAR]` pendientes.
- Entrega la sección y espera comentarios; no pases a Método sin que el investigador lo pida.
