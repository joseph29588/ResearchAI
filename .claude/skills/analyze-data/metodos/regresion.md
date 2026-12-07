# Módulo: regresión

## Elegir el modelo por la variable de resultado
Continua → lineal · binaria → logística · ordinal → ordinal acumulativa · conteo → Poisson/binomial negativa · tiempo hasta evento → Cox. Datos agrupados (varios pacientes por clínica, mediciones repetidas) → modelos mixtos o errores robustos por conglomerado.

## Reglas de diseño del modelo
- **Covariables definidas antes** por teoría o por un diagrama causal (DAG), no por significancia. Evita la selección paso a paso por p; si se hace selección de variables, decláralo exploratorio.
- Justifica el tamaño de muestra frente al número de parámetros (en logística, eventos por parámetro como orientación, no como regla fija).
- Declara si el objetivo es **explicar** (efecto de una exposición ajustado por confusores) o **predecir** (validación interna/externa, calibración y discriminación). Cambian las métricas y la interpretación.
- Interacciones y no linealidades (splines) solo si están justificadas de antemano; controla la multiplicidad si hay muchas pruebas.

## Diagnósticos
Linealidad, homocedasticidad, residuos, observaciones influyentes, multicolinealidad (VIF), separación perfecta en logística, calibración y discriminación si se predice. Muestra los gráficos en `output/` y di qué se hizo cuando fallan.

## Datos faltantes
Describe cuántos y por qué; análisis de casos completos solo si es defendible; imputación múltiple cuando el supuesto de datos faltantes al azar condicionado sea plausible, con análisis de sensibilidad.

## Reportar
Coeficientes con IC 95 % en escala interpretable (diferencia de medias, OR, RR, HR), N analizado en cada modelo, ajuste global con cautela (R², pseudo-R², AIC), no solo valores p. Modelo crudo y ajustado lado a lado.

## Software
R: `stats`, `car`, `performance`, `mice`, `lme4`, `survival`. Python: `statsmodels`, `scikit-learn`.

## Qué debe aparecer en Método
Variable de resultado y su escala, covariables y su justificación, tipo de modelo y por qué, supuestos evaluados y cómo, manejo de faltantes, tamaño de muestra, tratamiento de la multiplicidad, software y versiones.
