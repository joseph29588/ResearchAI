---
name: analyze-data
description: Analiza los datos de un artículo de forma reproducible (auditoría, plan de análisis, scripts, tablas y figuras) y deja las cifras clave en un archivo que el manuscrito lee. Tiene módulos por técnica - validación de escalas, regresión, ecuaciones estructurales (SEM), mediación y redes psicométricas. Usar cuando haya una base de datos que analizar o un análisis previo que reproducir.
---

# Análisis de datos

El flujo (pasos 0–4) es el mismo para cualquier técnica. La guía específica de cada técnica está en `metodos/`; léela **antes** de escribir el plan.

| Técnica | Módulo |
|---|---|
| Validación de escalas (AFE/AFC, fiabilidad, validez) | `metodos/escalas.md` |
| Regresión (lineal, logística, ordinal, conteo, mixtos) | `metodos/regresion.md` |
| Ecuaciones estructurales (SEM) | `metodos/sem.md` |
| Mediación (y moderación) | `metodos/mediacion.md` |
| Redes psicométricas | `metodos/redes.md` |

Si el investigador pide una técnica que no está en la tabla (supervivencia, series de tiempo, clustering, meta-análisis…), dilo, redacta un módulo nuevo con el mismo formato en `metodos/`, muéstraselo y espera su visto bueno antes de analizar.

## 0. Antes de tocar los datos
1. Lee `projects/<slug>/status.md`, `data/README.md` y, si existe, `data/instrumento/inventario-items.md`.
2. **Elige la técnica por la pregunta, no por costumbre.** Confirma con el investigador qué pregunta responde cada análisis. Varias técnicas pueden convivir (p. ej. AFC → SEM → mediación).
3. **Lenguaje de análisis.** Confirma R o Python y anótalo en `status.md`. Comprueba qué está instalado; SEM y redes se hacen sobre todo en R. No instales nada sin preguntar.
4. **Privacidad.** Inspecciona solo los **nombres de columnas** (no filas). Si hay nombre, domicilio, teléfono, correo, CURP o similares, detente y pide una copia desidentificada (ver `CLAUDE.md`). No cargues esas columnas aunque existan.

## 1. Auditoría (`analysis/00_auditoria.md`)
Dimensiones, tipos, faltantes por variable, duplicados, rangos imposibles, categorías mal escritas, ítems inversos y su recodificación, y **celdas con varias respuestas** (cuadrículas de Google Forms con "selecciona todas"). Reporta qué se corrigió y qué no; nunca modifiques el archivo original, trabaja sobre una copia en `analysis/`.

## 2. Plan de análisis (`analysis/plan.md`) → punto de aprobación (c)
Pregunta, variables, método (con el módulo correspondiente), supuestos y cómo se comprobarán, manejo de faltantes, tamaño de muestra y su justificación, y **criterios de decisión fijados antes de ver resultados**. Marca qué análisis son confirmatorios y cuáles exploratorios. Detente y espera el visto bueno.

## 3. Ejecución
- Scripts numerados en `analysis/` (`01_descriptivos`, `02_...`), semilla fija, ejecutables de principio a fin.
- Salidas en `analysis/output/`: tablas (CSV), figuras (PNG/SVG) y `resultados.json` con las cifras que citará el manuscrito, con nombres descriptivos.
- Guarda versiones de lenguaje y paquetes (`sessionInfo()` o `pip freeze`).
- Reporta todo lo planeado, también lo no significativo. Tamaños de efecto con intervalos de confianza. No elimines casos atípicos sin una regla previa.
- Si un supuesto falla, dilo y usa una alternativa justificada. Si cambias el plan, regístralo en `plan.md` con fecha y motivo.

## 4. Reproducibilidad
Ejecuta todo desde cero y confirma que las cifras de `resultados.json` no cambian. Presenta un resumen breve de hallazgos y limitaciones → punto de aprobación (d).

## Reglas transversales
- Los umbrales, criterios y recomendaciones de los módulos son guía de trabajo, no fuente citable. Antes de escribirlos en el manuscrito, verifica la referencia con `lit-search`.
- Cada módulo termina con "Qué debe aparecer en Método": `draft-methods` lo usa para redactar el apartado de análisis.
- Los datos transversales permiten asociaciones, no causalidad, aunque el modelo sea direccional.
