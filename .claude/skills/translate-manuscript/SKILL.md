---
name: translate-manuscript
description: Genera la versión en inglés (o español) de un manuscrito ya estable, con glosario fijo, las mismas claves de cita y las mismas cifras, y verifica que los números coincidan entre idiomas. Usar cuando el texto en español esté aprobado y se necesite la versión en inglés.
---

# Versión bilingüe

El español (`manuscript/manuscrito-es.qmd`) es la fuente de verdad. La versión en inglés se genera al final, cuando el texto está estable; traducir antes obliga a mantener dos versiones.

## Pasos
1. **Glosario.** Revisa `manuscript/glosario.csv` (parte de `templates/manuscript/glosario.csv`). Agrega los términos propios del artículo (nombres de constructos, subescalas, siglas) y pide validación al investigador antes de traducir.
2. **Traducir** a `manuscript/manuscrito-en.qmd`, sección por sección:
   - Mantén sin cambios las claves de cita `[@clave]`, los bloques de código y las referencias a figuras/tablas.
   - Respeta el glosario y el estilo del idioma (formato de decimales con punto en inglés; en español sigue el estilo de la revista).
   - Cambia `lang: en` en el encabezado.
3. **Verifica cifras:** `python -I .claude/skills/translate-manuscript/compare_numbers.py manuscript/manuscrito-es.qmd manuscript/manuscrito-en.qmd` (en macOS/Linux, `python3 -I`). Resuelve toda diferencia.
4. **Ítems del instrumento:** no los traduzcas automáticamente como si fueran la escala oficial en inglés. Un instrumento en otro idioma requiere un proceso formal (traducción directa, síntesis, retrotraducción, revisión por comité y prueba previa). Si se incluyen en el manuscrito, márcalos como "traducción de cortesía, no validada" salvo que ese proceso exista.
5. **Citas del texto:** `refs.bib` es único; los títulos de referencias en español se quedan en su idioma original.
6. **Revisión humana.** Recuerda al investigador que un hablante nativo o un servicio de edición debe revisar el inglés; algunas revistas lo piden.
7. Renderiza ambas versiones con Quarto y confirma que no hay errores.
