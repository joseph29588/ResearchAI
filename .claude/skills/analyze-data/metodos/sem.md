# Módulo: ecuaciones estructurales (SEM)

## Antes de estimar
- **El modelo se especifica antes de ver los datos**, con diagrama y base teórica. Define también los modelos alternativos que se compararán.
- **Dos pasos:** primero el modelo de medida (AFC) y solo si es aceptable, el modelo estructural.
- **Identificación:** grados de libertad ≥ 0, métrica de cada latente fijada, y como orientación al menos tres indicadores por factor.
- **Estimador según los datos:** ítems aproximadamente continuos → máxima verosimilitud robusta; ítems ordinales (p. ej. 3–5 categorías) → estimadores para ordinales (DWLS/WLSMV) con correlaciones policóricas.
- **Tamaño de muestra:** no hay una regla única; depende de la complejidad, las cargas y el tipo de datos. Justifícalo con una referencia verificada o con simulación, y di la relación N/parámetros.
- Datos faltantes: FIML o imputación múltiple; reporta cuántos.

## Evaluación
- Reporta χ² con gl, CFI, TLI, RMSEA con IC y SRMR. Los umbrales son orientativos: cita la fuente que uses (verificada) y no declares "buen ajuste" solo por cruzar un umbral.
- Revisa cargas, correlaciones residuales y estimaciones imposibles (varianzas negativas).
- **Índices de modificación:** solo con justificación teórica; cualquier modificación se declara como exploratoria y se valida en otra muestra o división.
- **Invarianza de medición** (configural, métrica, escalar) antes de comparar grupos.
- Compara modelos alternativos con criterios apropiados (diferencia de χ² para anidados, AIC/BIC para no anidados).

## Reportar
Diagrama del modelo final, cargas estandarizadas, coeficientes estructurales con IC, R² de endógenas, N, estimador, tratamiento de faltantes, modificaciones y su justificación.

## Software
R: `lavaan`, `semTools`. Python: `semopy` (menos completo, sobre todo para ordinales e invarianza). Comprueba si R está instalado; si no, pide permiso antes de instalarlo.

## Qué debe aparecer en Método
Modelo y justificación teórica, estrategia de dos pasos, estimador y por qué, tratamiento de ordinales y faltantes, índices de ajuste y criterios citados, política de modificaciones, invarianza si aplica, software y versiones.
