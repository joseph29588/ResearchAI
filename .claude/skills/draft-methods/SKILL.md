---
name: draft-methods
description: Redacta la sección de Método a partir de documentos reales del proyecto (cuestionario, protocolo, scripts de análisis, plan de análisis), siguiendo la guía de reporte aplicable. Marca como pendiente todo lo que no esté documentado. Usar cuando el Método esté en `no tengo`, `parcial` o `borrador/ideas`.
---

# Método

## Entradas
- `status.md` (tipo de estudio, guía de reporte: COSMIN/STROBE/CONSORT/PRISMA según aplique).
- `data/instrumento/inventario-items.md` y el cuestionario original.
- `analysis/plan.md`, `analysis/00_auditoria.md` y las versiones de software de `analysis/output/`.
- Borradores previos del investigador.

## Subsecciones habituales (adapta a la guía)
Diseño y contexto · Participantes y muestreo (criterios, tamaño de muestra y su justificación, periodo y lugar) · Instrumento (origen de cada apartado, número de ítems, formato de respuesta, puntuación) · Procedimiento de recolección · Procedimiento de validación (qué se hizo y en qué orden) · Análisis estadístico (software y versión, métodos, criterios) · Aspectos éticos.

## Reglas
- **Solo lo documentado.** Si el investigador dice "validado" pero no hay evidencia del proceso (jueces, piloto, muestra), escribe `[DECISIÓN] describir proceso de validación` y no lo inventes ni lo insinúes.
- **Atribución de ítems.** Cita las fuentes originales de cada apartado (por ejemplo, el instrumento original y no solo un estudio que lo usó). Si el origen de un apartado no está declarado, `[DECISIÓN]`.
- **Aspectos éticos obligatorios:** comité que aprobó (o exención), consentimiento informado y tratamiento de datos personales. Si falta cualquiera, `[VERIFICAR]` en negritas; no redactes una declaración de aprobación que no exista.
- Todo el análisis descrito debe coincidir con lo ejecutado en `analysis/`; si difieren, señálalo.
- Describe limitaciones de captura conocidas (p. ej. formulario en línea, cuadrículas con varias respuestas).
- Escribe en `drafts/02_metodo.md`, cita con `[@clave]` y lista los pendientes al final.
