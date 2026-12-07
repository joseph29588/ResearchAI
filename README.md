# ResearchAI

Asistente para redactar artículos científicos con [Claude Code](https://claude.com/claude-code), en modo **copiloto**: Claude propone y ejecuta por etapas, y el investigador aprueba antes de avanzar.

## Flujo de trabajo

```
literatura → introducción → método → análisis de datos → resultados → discusión → revisión
```

Los puntos donde Claude se detiene a esperar aprobación son: (a) pregunta/hipótesis, (b) tabla de evidencia, (c) plan de análisis y (d) resultados.

## Principios

- **Citas verificadas.** Solo se cita lo verificado (DOI o Undermind); cada afirmación apunta a una fila de `literature/evidence.md`. Sin respaldo se marca `[SIN CITA]`.
- **Análisis reproducible.** Todo análisis vive en código dentro de `analysis/`, con versiones de librerías, semilla y supuestos registrados.
- **Números desde scripts.** Las cifras del manuscrito provienen de los scripts, no se reescriben a mano.
- **No inventar.** Nada de datos, resultados ni referencias fabricados; lo no verificado se marca `[VERIFICAR]` o `[DECISIÓN]`.
- **Material del usuario primero.** Se integran los borradores existentes respetando la voz del investigador.
- **Privacidad de datos.** Los datos de pacientes son sensibles: no se leen columnas con nombre, domicilio u otros identificadores; en `data/` solo van bases desidentificadas. Para publicar se confirma el dictamen de ética y el consentimiento informado.
- **Uso de IA.** Revisar la política de la revista objetivo y declarar el uso de IA cuando se requiera.

## Skills

| Skill | Para qué sirve |
|---|---|
| `intake` | Inicia un artículo: entrevista sobre el material existente, crea el proyecto e ingiere lo que ya hay |
| `lit-search` | Búsqueda de literatura (Undermind, OpenAlex, PubMed/Europe PMC y exportaciones RIS de bases institucionales), tabla de evidencia y `refs.bib` verificado por DOI en OpenAlex y Crossref |
| `analyze-data` | Auditoría de datos, plan de análisis, scripts reproducibles y cifras para el manuscrito |
| `draft-intro` | Introducción en embudo, solo con la tabla de evidencia aprobada |
| `draft-methods` | Método con sus apartados (diseño, participantes, instrumentos, procedimiento, análisis, ética…) |
| `draft-results-discussion` | Resultados y Discusión ligados a las salidas del análisis, sin sobreafirmar |
| `review-manuscript` | Revisión tipo árbitro: citas, cifras, guía de reporte, afirmaciones y privacidad |
| `translate-manuscript` | Versión en inglés (o español) con glosario fijo y verificación de cifras entre idiomas |

`analyze-data` incluye un módulo por técnica en `.claude/skills/analyze-data/metodos/`: validación de escalas, regresión, ecuaciones estructurales (SEM), mediación y redes psicométricas. Son guías de trabajo todavía no probadas con datos reales: los umbrales y criterios deben verificarse con su fuente antes de citarlos.

## Estructura del repositorio

```
ResearchAI/
├── CLAUDE.md              # Instrucciones y reglas del flujo para Claude Code
├── README.md
├── .claude/skills/        # Skills del proyecto (ver tabla anterior)
│   └── analyze-data/metodos/   # Módulos por técnica de análisis
├── tools/                 # Scripts de literatura (solo Python estándar, ver abajo)
├── templates/
│   ├── status.md          # Plantilla de estado de un artículo
│   └── manuscript/        # Quarto, estilos de cita APA 7 y Vancouver/NLM, glosario es-en
└── projects/              # Un subdirectorio por artículo (NO se versiona, ver abajo)
```

### Estructura de un artículo

Cada artículo vive en `projects/<articulo>/`:

```
projects/<articulo>/
├── status.md        # Estado por sección, decisiones y aprobaciones
├── literature/      # Tabla de evidencia (evidence.md) y material de lectura
├── data/            # Bases desidentificadas, diccionario e instrumento (data/instrumento/)
├── analysis/        # Código de análisis y sus salidas (analysis/output/)
├── drafts/          # Un archivo por sección (01_introduccion.md, 02_metodo.md, ...)
├── manuscript/      # Manuscrito en Quarto (manuscrito-es.qmd, _quarto.yml, csl/)
└── refs.bib         # Referencias verificadas
```

## Herramientas de literatura (`tools/`)

Scripts de Python 3 sin dependencias externas, que `lit-search` ejecuta. Cada uno imprime en stderr la URL de consulta y la fecha, para registrar la búsqueda (PRISMA-S).

| Script | Qué hace |
|---|---|
| `openalex.py` | `search` (búsqueda con filtros de año e idioma), `cited-by` y `refs` (seguimiento de citas), `verify` (DOI, retractación, acceso abierto) |
| `pubmed.py` | `pubmed` (sintaxis PubMed/MeSH), `epmc` (Europe PMC, incluye preprints) y `fetch` (registros por PMID) |
| `crossref.py` | `verify` (DOI y avisos de retractación o corrección) y `bibtex` (entrada oficial para `refs.bib`) |
| `import_ris.py` | Importa exportaciones RIS de PsycInfo, Scopus, Web of Science, CINAHL, Embase, etc., y quita duplicados |

**Bases de la universidad.** Claude no inicia sesión en portales institucionales ni guarda credenciales: sus licencias prohíben la extracción automatizada. El investigador busca en el portal, exporta en RIS y Claude importa y verifica los resultados.

**Variables de entorno opcionales** (nunca en archivos del proyecto): `OPENALEX_MAILTO`, `CROSSREF_MAILTO` y `NCBI_MAILTO` (correo para la cola prioritaria de cada servicio) y `NCBI_API_KEY` (más cuota en PubMed).

## Uso

Instalación paso a paso (macOS y Windows): [INSTALACION.md](INSTALACION.md).

1. Abre esta carpeta con Claude Code.
2. Para empezar un artículo nuevo, pídele a Claude que use la skill `intake` (o retoma uno existente: Claude siempre lee primero `projects/<articulo>/status.md`).
3. Responde a la entrevista sobre qué material ya existe por sección; Claude trabaja **solo en lo que falta**.
4. Revisa y aprueba en cada punto de aprobación.
5. Pide cada etapa por su skill: `lit-search` (usa Undermind y los scripts de `tools/`), `analyze-data`, `draft-intro`, `draft-methods`, `draft-results-discussion`, `review-manuscript` y, al final, `translate-manuscript`.
6. Para generar el manuscrito: `quarto render manuscrito-es.qmd --to docx` desde `projects/<articulo>/manuscript/`. Para cambiar de APA 7 a Vancouver, edita `csl:` en `_quarto.yml`.

## Sobre la carpeta `projects/`

El contenido de `projects/` **no se sube a GitHub** (ver `.gitignore`): contiene datos, borradores y manuscritos inéditos que pueden ser sensibles o estar sujetos a confidencialidad. Solo se versiona el marcador `projects/.gitkeep` para conservar la carpeta. Si necesitas respaldar o compartir un artículo concreto, hazlo por otro medio o ajusta el `.gitignore` de forma deliberada.

## Requisitos

- [Claude Code](https://claude.com/claude-code)
- Conector de Undermind (búsqueda profunda de literatura) y conexión a internet para los scripts de `tools/` (OpenAlex, PubMed, Crossref; gratuitos, sin clave)
- [Quarto](https://quarto.org) (incluye Pandoc) para generar el manuscrito en Word
- Python y/o R para los análisis de cada proyecto (según lo que se defina en su plan de análisis). SEM y redes psicométricas se hacen sobre todo en R
