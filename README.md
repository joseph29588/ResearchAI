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
- **Uso de IA.** Revisar la política de la revista objetivo y declarar el uso de IA cuando se requiera.

## Estructura del repositorio

```
ResearchAI/
├── CLAUDE.md              # Instrucciones y reglas del flujo para Claude Code
├── README.md
├── .claude/skills/        # Skills del proyecto
│   ├── intake/            # Inicia un artículo y ingiere el material existente
│   └── lit-search/        # Búsqueda de literatura y tabla de evidencia (Undermind)
├── templates/
│   └── status.md          # Plantilla de estado de un artículo
└── projects/              # Un subdirectorio por artículo (NO se versiona, ver abajo)
```

### Estructura de un artículo

Cada artículo vive en `projects/<articulo>/`:

```
projects/<articulo>/
├── status.md        # Estado por sección, decisiones y aprobaciones
├── literature/      # Tabla de evidencia (evidence.md) y material de lectura
├── data/            # Datos e instrumentos
├── analysis/        # Código de análisis y sus salidas
├── drafts/          # Un archivo por sección (01_introduccion.md, 02_metodo.md, ...)
└── refs.bib         # Referencias verificadas
```

## Uso

1. Abre esta carpeta con Claude Code.
2. Para empezar un artículo nuevo, pídele a Claude que use la skill `intake` (o retoma uno existente: Claude siempre lee primero `projects/<articulo>/status.md`).
3. Responde a la entrevista sobre qué material ya existe por sección; Claude trabaja **solo en lo que falta**.
4. Revisa y aprueba en cada punto de aprobación.
5. Para buscar literatura usa la skill `lit-search`, que requiere el conector de Undermind.

## Sobre la carpeta `projects/`

El contenido de `projects/` **no se sube a GitHub** (ver `.gitignore`): contiene datos, borradores y manuscritos inéditos que pueden ser sensibles o estar sujetos a confidencialidad. Solo se versiona el marcador `projects/.gitkeep` para conservar la carpeta. Si necesitas respaldar o compartir un artículo concreto, hazlo por otro medio o ajusta el `.gitignore` de forma deliberada.

## Requisitos

- [Claude Code](https://claude.com/claude-code)
- Conector de Undermind (para la búsqueda de literatura)
- Python y/o R para los análisis de cada proyecto (según lo que se defina en su plan de análisis)
