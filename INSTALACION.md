# Instalación y primer uso

Funciona en **macOS y Windows**. Las skills son archivos de texto (Markdown) y los scripts (`compare_numbers.py` y los de `tools/`) son Python estándar, así que no dependen del sistema operativo.

## 1. Requisitos

| Qué | Para qué | Obligatorio |
|---|---|---|
| Cuenta de Claude y [Claude Code](https://code.claude.com/docs/en/setup) | Ejecutar el asistente | Sí |
| Git | Descargar el proyecto | Sí |
| [Quarto](https://quarto.org/docs/download) (incluye Pandoc) | Generar el manuscrito en Word | Sí |
| Python 3 | Scripts de `tools/` (literatura), comparación de cifras y análisis en Python | Sí |
| R | Análisis de SEM y redes psicométricas (los módulos lo recomiendan) | Solo si lo necesitas |
| Conector de Undermind | Búsqueda profunda de literatura (`lit-search`) | Sí, para esa skill |
| Internet | OpenAlex, PubMed/Europe PMC y Crossref (gratuitos, sin clave) | Sí, para `tools/` |

## 2. Instalar

### macOS
1. **Claude Code:** `brew install --cask claude-code` (Homebrew), o el instalador nativo que indica la [documentación oficial](https://code.claude.com/docs/en/setup). Comprueba los requisitos de versión de macOS en esa página y ejecuta `claude doctor` para verificar.
2. **Quarto:** `brew install --cask quarto`, o descarga el instalador desde [quarto.org](https://quarto.org/docs/download). Verifica con `quarto --version`. Quarto 1.11 necesita macOS 12 o superior.
3. **Python 3:** comprueba con `python3 --version`. Si falta, instala desde [python.org](https://www.python.org/downloads/) o con Homebrew.
4. **Git:** `git --version`; si no está, macOS ofrecerá instalar las herramientas de línea de comandos de Xcode.
5. **R** (opcional): instalador de [CRAN](https://cloud.r-project.org).

### Windows
1. **Claude Code:** sigue la [documentación oficial](https://code.claude.com/docs/en/setup).
2. **Quarto:** `winget install --id Posit.Quarto -e`. Abre una terminal nueva y verifica con `quarto --version`.
3. **Python 3:** [python.org](https://www.python.org/downloads/) y comprueba con `python --version`.
4. **Git:** [git-scm.com](https://git-scm.com/download/win).
5. **R** (opcional): instalador de [CRAN](https://cloud.r-project.org).

## 3. Descargar el proyecto

```bash
git clone https://github.com/joseph29588/ResearchAI.git
cd ResearchAI
```

Si el repositorio es privado, antes inicia sesión en GitHub (por ejemplo con `gh auth login`).

## 4. Conectar Undermind
Conecta Undermind en tu cuenta de Claude (sección de conectores) y entra a Claude Code con esa misma cuenta. Dentro de Claude Code, el comando `/mcp` debe mostrar Undermind como conectado. Sin él, `lit-search` no puede buscar.

### Herramientas de literatura (opcional)
`tools/` no necesita instalación: son scripts de Python estándar. Para comprobar que funcionan:
```bash
python3 tools/openalex.py verify 10.1038/nature14539   # en Windows: python
```
Opcional: define tu correo para la cola prioritaria de cada servicio (no lo escribas en archivos del proyecto).
- macOS/Linux (en `~/.zshrc`): `export OPENALEX_MAILTO="tu@correo"`, y lo mismo con `CROSSREF_MAILTO` y `NCBI_MAILTO`.
- Windows (PowerShell): `setx OPENALEX_MAILTO "tu@correo"` (abre una terminal nueva después).
- `NCBI_API_KEY` (opcional) da más cuota en PubMed.

**Bases de la universidad** (PsycInfo, Scopus, Web of Science, etc.): busca tú en el portal institucional y exporta los resultados en formato **RIS**; Claude los importa con `tools/import_ris.py`. No compartas tu usuario ni contraseña con Claude ni los guardes en el proyecto.

## 5. Primer uso
1. Dentro de la carpeta, ejecuta `claude`. Acepta confiar en la carpeta cuando lo pregunte.
2. Escribe, por ejemplo: *"Usa la skill intake para empezar un artículo nuevo"*.
3. Responde la entrevista: qué material ya tienes por sección. Claude trabaja solo en lo que falta y se detiene en cada punto de aprobación.
4. Pide cada etapa por su skill (ver tabla en el [README](README.md)).

## 6. Qué NO viene con el repositorio
- **`projects/`** no se versiona (datos, borradores e inéditos). Para pasar un artículo a otro equipo, cópialo por otro medio seguro.
- **La memoria de Claude** (preferencias guardadas en tu usuario) es local y no viaja. Los valores por defecto del flujo sí están en `CLAUDE.md`.

## 7. Privacidad
Si guardas el proyecto en una carpeta sincronizada con la nube (OneDrive, iCloud Drive, Dropbox), todo lo que haya en `data/` se sube a ese servicio. Usa solo bases **desidentificadas** (sin nombre, domicilio ni otros identificadores) y deja la base original fuera del proyecto.

## 8. Diferencias entre sistemas
- En macOS el intérprete se llama `python3`; donde las skills dicen `python`, usa `python3`.
- Rutas con `/` en macOS y con `\` en Windows. Las skills usan `/`.
- `quarto` suele quedar en el PATH tras instalarlo; en Windows, si una terminal ya abierta no lo encuentra, ábrela de nuevo o usa `C:\Program Files\Quarto\bin\quarto.exe`.

## 9. Problemas frecuentes
| Síntoma | Qué revisar |
|---|---|
| `quarto: command not found` | Abre una terminal nueva; comprueba la instalación con `quarto --version` |
| `lit-search` no encuentra Undermind | `/mcp` en Claude Code; revisa que usas la cuenta donde conectaste Undermind |
| Un script de `tools/` falla con "No se pudo conectar" o "Error HTTP" | Revisa tu conexión o proxy; con HTTP 429 espera un momento o define el correo/clave opcional |
| No aparecen las skills | Abre Claude Code **dentro** de la carpeta `ResearchAI` (están en `.claude/skills/`) |
| `python` no existe en macOS | Usa `python3` |
