# Módulo: mediación (y moderación)

## Lo que se puede afirmar
Una hipótesis de mediación supone un orden causal X → M → Y. Con datos transversales solo se prueba si los datos son **consistentes** con ese modelo, no que M explique la relación. Redáctalo así ("consistente con una mediación", no "M media el efecto").

## Antes de estimar
- Justifica teóricamente el orden X → M → Y y declara las hipótesis antes del análisis.
- **Confusión:** el efecto indirecto requiere que no haya confusores sin medir de X–M, M–Y y X–Y, ni confusores de M–Y afectados por X. Identifica y mide los que se puedan; menciona los que no.
- Escala de las variables: si M o Y son binarias u ordinales, usa un método adecuado a esa escala (modelos con la función de enlace correcta o enfoque contrafactual) y no una regresión lineal por defecto.
- Si M o X son constructos medidos con error, considera estimar el modelo con latentes en SEM (ver `sem.md`).

## Estimación
- Efecto indirecto como producto de coeficientes (a × b) con **intervalos de confianza por bootstrap** (miles de remuestreos, semilla fija); reporta también efecto directo, total y, con cautela, la proporción mediada.
- No concluyas "mediación completa" solo porque el efecto directo deje de ser significativo.
- Varios mediadores: efectos indirectos específicos y el total; moderación (moderated mediation) solo si estaba prevista.
- Análisis de sensibilidad frente a confusión no medida cuando sea posible.

## Reportar
Diagrama con coeficientes a, b, c y c', IC bootstrap del efecto indirecto, N, número de remuestreos, covariables y su justificación.

## Software
R: `lavaan`, `mediation`, `psych::mediate`. Python: `statsmodels` con bootstrap propio.

## Qué debe aparecer en Método
Modelo hipotetizado y su base teórica, covariables, método de estimación del efecto indirecto y del bootstrap, supuestos y limitaciones causales, software y versiones.
