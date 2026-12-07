# Módulo: validación de escalas

Marco de reporte: COSMIN. Cada paso se decide en `plan.md`, no se improvisa.

## Procedimiento
- **Ítems:** distribución, efecto piso/techo, asimetría, correlación ítem–total, faltantes.
- **Estructura:** justifica o usa muestras separadas para exploratorio y confirmatorio; KMO y Bartlett; número de factores con análisis paralelo; con ítems ordinales (p. ej. 3 categorías) usa correlaciones policóricas y un estimador para datos ordinales en el AFC (ver `sem.md`); reporta cargas, correlaciones entre factores e índices de ajuste.
- **Conocimientos dicotómicos (correcto/incorrecto):** dificultad y discriminación por ítem, KR-20; no apliques un modelo factorial lineal sin justificarlo. Aclara cómo se codifica "no estoy seguro(a)".
- **Fiabilidad:** omega de McDonald y alfa **por subescala**, no solo total; test–retest con ICC solo si existe segunda medición.
- **Validez:** convergente o de grupos conocidos con variables disponibles y **con hipótesis escritas antes del análisis**; no uses la HbA1c u otro indicador clínico como patrón oro.
- **Contenido:** el índice de validez de contenido por jueces es un análisis aparte; no lo infieras de la base de pacientes.
- Puntos de corte de la escala: se proponen con criterio explícito o se omiten; no los inventes.

## Software
R: `psych`, `lavaan`, `semTools`. Python: `factor_analyzer`, `pingouin`, `semopy` (menos maduro para ordinales).

## Qué debe aparecer en Método
Muestra y su división (si la hay), tratamiento de ítems ordinales/dicotómicos y de "no estoy seguro(a)", criterios de retención de ítems fijados de antemano, método de extracción/rotación y de decisión del número de factores, estimador del AFC e índices de ajuste, coeficientes de fiabilidad por subescala, hipótesis de validez, software y versiones.
