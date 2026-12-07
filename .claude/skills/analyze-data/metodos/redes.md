# Módulo: redes psicométricas

## Cuándo usarlas
Cuando la pregunta es sobre **interrelaciones** entre ítems, síntomas o variables (nodos y aristas = asociaciones parciales). No sustituyen un análisis factorial ni demuestran causalidad; las redes transversales no están dirigidas.

## Estimación
- Datos ordinales → correlaciones policóricas o de Spearman. Estándar para datos aproximadamente gaussianos/ordinales: modelo gráfico gaussiano regularizado (EBICglasso). Datos mixtos → modelos gráficos mixtos.
- Reporta el parámetro de regularización/selección de umbral y la relación nodos/parámetros frente al N: con muchos nodos y pocas personas la red es inestable.
- Visualiza con un **layout fijo** (para poder comparar redes) y entrega la matriz de pesos como material suplementario.

## Precisión y estabilidad (obligatorio)
- Bootstrap de aristas para sus intervalos de confianza.
- Bootstrap de casos eliminados para la centralidad y su **coeficiente de estabilidad (CS)**. No interpretes diferencias de centralidad si la estabilidad es insuficiente. Verifica con `lit-search` el tutorial de referencia (Epskamp, Borsboom y Fried, 2018) y los criterios que propone antes de citarlos.
- Centralidad: fuerza (strength), y *expected influence* si hay aristas negativas. Centralidad no equivale a importancia causal ni a mejor blanco de intervención.

## Comparación de redes entre grupos
Pruebas de comparación de redes (permutación) con tamaños de muestra adecuados en cada grupo; reporta diferencias de estructura global y de aristas, y corrige la multiplicidad.

## Software
R: `bootnet`, `qgraph`, `mgm`, `NetworkComparisonTest`. Python tiene opciones limitadas: se recomienda R (comprueba si está instalado; si no, pide permiso antes de instalarlo).

## Qué debe aparecer en Método
Tipo de correlación y de modelo, regularización y criterio de selección, tratamiento de ordinales y faltantes, procedimientos de bootstrap y número de remuestreos, métricas de centralidad, comparación de redes si aplica, software y versiones.
