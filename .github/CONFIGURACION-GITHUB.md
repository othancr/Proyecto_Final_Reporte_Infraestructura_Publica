# Configuración de GitHub

Este documento explica cómo se configuraron (o cómo configurar manualmente) las funcionalidades de GitHub que acompañan al repositorio. Sirve también para replicar la configuración al reutilizar la plantilla.

## Qué incluye el repositorio

| Elemento | Ubicación | Cómo se aplica |
|---|---|---|
| Plantillas de Issues (hipótesis, experimento, riesgo) | `.github/ISSUE_TEMPLATE/` | Automático al estar en la rama principal |
| Plantilla de Pull Request | `.github/pull_request_template.md` | Automático |
| Etiquetas | `.github/configuracion/labels.json` | `scripts/configurar_github.sh` |
| Milestones | `.github/configuracion/milestones.json` | `scripts/configurar_github.sh` |
| Issues iniciales | `.github/configuracion/issues.json` | `scripts/configurar_github.sh` |
| Verificación automática en PR | `.github/workflows/verificar.yml` | Automático (GitHub Actions) |

## 1. Etiquetas, milestones e Issues

Con [GitHub CLI](https://cli.github.com/) autenticado y `jq` instalado:

```bash
REPO=Universidad-Cenfotec/cita-agil-innovacion bash scripts/configurar_github.sh
```

El script es idempotente: puede ejecutarse de nuevo sin duplicar elementos.

**Familias de etiquetas:** `tipo:*` (hipótesis, experimento, evidencia, riesgo, incertidumbre, actividad, pregunta, decisión), `dim:*` (las cuatro dimensiones de seguimiento), `prioridad:*`, y etiquetas transversales (`requiere-revision-humana`, `privacidad`, `equidad`, `ejercicio-estudiantes`, `retroalimentacion`).

**Milestones** (orientados a objetivos de aprendizaje y transformación, no a entregables):

- M0 · Comprender las causas de ausencia (cerrado, historial)
- M1 · Evidencia concluyente sobre reasignación
- M2 · Inclusión de personas 65+ y no respondientes
- M3 · Condiciones institucionales para escalar
- M4 · Barreras estructurales y oferta de atención

## 2. GitHub Projects (tablero visual)

Los Projects de organización no pueden crearse con el token de Actions. Para configurarlo manualmente:

1. En la organización: **Projects → New project → Board**. Nombre sugerido: `CitaÁgil · Tablero de innovación`.
2. Crea un campo de selección **Estado de conocimiento** con valores: `Pendiente de evaluación`, `En experimentación`, `Parcialmente respaldada`, `Respaldada provisionalmente`, `Contradicha`, `No concluyente`.
3. Crea un campo **Dimensión** (`Ejecución`, `Aprendizaje`, `Transformación`, `Valor`).
4. Agrupa la vista Board por `Status` (Todo / In progress / Done) y crea una segunda vista Table agrupada por `Milestone`.
5. En **Settings → Workflows → Auto-add to project**, filtra `repo:Universidad-Cenfotec/cita-agil-innovacion is:issue,pr` para agregar automáticamente Issues nuevos.
6. Para Issues existentes: en la vista Table, escribe `#` en la última fila, elige el repositorio y agrega los Issues, o pega sus URLs.
7. Vincula el proyecto al repositorio desde la pestaña **Projects** del repositorio.

## 3. Repositorio como plantilla

**Settings → General → Template repository** ✅. Así cualquier persona puede crear un proyecto nuevo con **Use this template**.

## 4. GitHub Pages (para ver el dashboard y la presentación)

GitHub muestra el código de los archivos HTML, no la página. Para verlos en el navegador:

**Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)`**.

Las páginas quedan en `https://universidad-cenfotec.github.io/cita-agil-innovacion/07-visualizaciones/dashboard.html` y `…/08-comunicacion/presentacion.html`. Alternativa: descargar el archivo y abrirlo localmente (no tiene dependencias externas).

## 5. Verificación automática

El flujo `.github/workflows/verificar.yml` ejecuta `scripts/verificar_consistencia.py` en cada Pull Request y en cada push a `main`. Si un cambio rompe cifras, enlaces o identificadores, el check falla.

Contenido de referencia (por si necesitas recrearlo):

```yaml
name: Verificar consistencia
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  verificar:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python3 scripts/verificar_consistencia.py
```

## 6. Protección de rama sugerida

**Settings → Branches → Add rule** para `main`: exigir Pull Request y que el check "Verificar consistencia" pase. Esto refuerza la regla de que ningún cambio (humano o de IA) entra sin revisión.

## Nota sobre el historial de commits

El historial reconstruye la evolución **simulada** del proyecto por semanas. Las fechas de los commits son las fechas reales en que se construyó el repositorio y no representan actividades reales de un proyecto en ejecución.
