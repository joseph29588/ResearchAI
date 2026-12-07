---
name: analyze-data
description: Analiza los datos de un artículo de forma reproducible (auditoría, plan de análisis, scripts, tablas y figuras) y deja las cifras clave en un archivo que el manuscrito lee. Incluye un módulo para validación de escalas (estructura factorial, fiabilidad, validez). Usar cuando haya una base de datos que analizar o un análisis previo que reproducir.
---

# Análisis de datos

## 0. Antes de tocar los datos
1. Lee `projects/<slug>/status.md`, `data/README.md` y, si existe, `data/instrumento/inventario-items.md`.
2. **Lenguaje de análisis.** Confirma R o Python y anótalo en `status.md`. Si es R, comprueba que esté instalado (al 2026-12-07 no lo estaba en este equipo; Python 3.13 sí). No instales nada sin preguntar.
3. **Privacidad.** Inspecciona solo los **nombres de columnas** (no filas). Si hay nombre, domicilio, teléfono, correo, CURP o similares, detente y pide una copia desidentificada (ver `CLAUDE.md`). No cargues esas columnas aunque existan.

## 1. Auditoría (`analysis/00_auditoria.md`)
Dimensiones, tipos, faltantes por variable, duplicados, rangos imposibles, categorías mal escritas, ítems inversos y su recodificación, y **celdas con varias respuestas** (cuadrículas de Google Forms con "selecciona todas"). Reporta qué se corrigió y qué no; nunca modifiques el archivo original, trabaja sobre una copia en `analysis/`.

## 2. Plan de análisis (`analysis/plan.md`) → punto de aprobación (c)
Pregunta, variables, métodos, supuestos y cómo se comprobarán, manejo de faltantes, tamaño de muestra y relación sujetos/ítems, y **criterios de decisión fijados antes de ver resultados** (por ejemplo, cuándo se elimina un ítem). Detente y espera el visto bueno.

## 3. Ejecución
- Scripts numerados en `analysis/` (`01_descriptivos`, `02_...`), semilla fija, ejecutables de principio a fin.
- Salidas en `analysis/output/`: tablas (CSV), figuras (PNG/SVG) y `resultados.json` con las cifras que citará el manuscrito, con nombres descriptivos.
- Guarda versiones de lenguaje y paquetes (`sessionInfo()` o `pip freeze`).
- Reporta todo lo planeado, también lo no significativo. Tamaños de efecto con intervalos de confianza. No elimines casos atípicos sin una regla previa.
- Si un supuesto falla, dilo y usa una alternativa justificada.

## 4. Reproducibilidad
Ejecuta todo desde cero y confirma que las cifras de `resultados.json` no cambian. Presenta un resumen breve de hallazgos y limitaciones → punto de aprobación (d).

## Módulo: validación de escalas (propuesta, a confirmar con el investigador)
Marco de reporte: COSMIN. Cada paso se decide en `plan.md`, no se improvisa.
- **Ítems:** distribución, efecto piso/techo, asimetría, correlación ítem–total, faltantes.
- **Estructura:** justifica o usa muestras separadas para exploratorio y confirmatorio; KMO y Bartlett; número de factores con análisis paralelo; con ítems ordinales (p. ej. 3 categorías) usa correlaciones policóricas y un estimador para datos ordinales en el AFC; reporta cargas, correlaciones entre factores e índices de ajuste con umbrales citados de una fuente verificada.
- **Conocimientos dicotómicos (correcto/incorrecto):** dificultad y discriminación por ítem, KR-20; no apliques un modelo factorial lineal sin justificarlo. Aclara cómo se codifica "no estoy seguro(a)".
- **Fiabilidad:** omega de McDonald y alfa **por subescala**, no solo total; test–retest con ICC solo si existe segunda medición.
- **Validez:** convergente o de grupos conocidos con variables disponibles y **con hipótesis escritas antes del análisis**; no uses la HbA1c u otro indicador clínico como patrón oro.
- **Contenido:** el índice de validez de contenido por jueces es un análisis aparte; no lo infieras de la base de pacientes.
- Puntos de corte de la escala: se proponen con criterio explícito o se omiten; no los inventes.
