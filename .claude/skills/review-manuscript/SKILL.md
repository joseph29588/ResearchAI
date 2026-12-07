---
name: review-manuscript
description: Revisión crítica del manuscrito, como lo haría un árbitro y un verificador de consistencia (citas, cifras, guía de reporte, afirmaciones frente a evidencia, privacidad). Usar antes de enviar el artículo o al cerrar cada sección importante.
---

# Revisión del manuscrito

Produce `projects/<slug>/drafts/revision-<fecha>.md` con hallazgos clasificados: **crítico** (invalida o expone al investigador), **importante** (un árbitro lo señalaría), **menor** (estilo).

## Verificaciones mecánicas
1. **Citas:** cada `[@clave]` existe en `refs.bib`; cada entrada de `refs.bib` se usa; cada cita corresponde a una fila de `evidence.md`. Reporta claves huérfanas y referencias sin citar.
2. **Cifras:** cada número del texto coincide con `analysis/output/` (y entre la versión en español e inglés si ambas existen; usa `.claude/skills/translate-manuscript/compare_numbers.py`).
3. **Marcas pendientes:** lista todos los `[SIN CITA]`, `[VERIFICAR]`, `[DECISIÓN]` y `[PENDIENTE]` que sigan en el texto.
4. **Privacidad:** busca nombres, domicilios o identificadores en texto, tablas y salidas.

## Revisión de contenido
5. **Guía de reporte:** recorre la lista (COSMIN/STROBE/CONSORT/PRISMA) y marca ítem por ítem cumplido / parcial / ausente, con dónde está.
6. **Coherencia:** objetivo ↔ métodos ↔ resultados ↔ conclusión; el resumen dice lo mismo que el cuerpo.
7. **Afirmaciones vs. evidencia:** busca sobreafirmaciones (causalidad en estudio transversal, "validado" sin evidencia en el texto, "primera escala" sin búsqueda que lo respalde).
8. **Aspectos éticos:** aprobación, consentimiento y datos personales declarados.
9. **Perspectiva de árbitro:** las 5 objeciones más probables y cómo responderlas con lo que ya hay o qué análisis faltaría.
10. **Política de la revista:** longitud, formato de referencias, declaración de uso de IA y de disponibilidad de datos.

## Reglas
- No corrijas el manuscrito en esta skill: reporta. Las correcciones se hacen después y con el visto bueno del investigador.
- No marques algo como correcto si no lo verificaste; di qué quedó sin revisar.
