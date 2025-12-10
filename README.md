# Netflix Dashboard — Instrucciones de instalación y uso

Este repositorio contiene un **single-file Dash app** (`netflix_dashboard_app.py`) que carga un dataset de títulos de Netflix y genera un dashboard (top directores, comparación Series vs Películas, comparativa por categorías `listed_in`).

---

## Requisitos previos

1. **Python 3.8+** (se probó con Python 3.10/3.11/3.13). Descárgalo e instálalo desde [https://www.python.org/downloads/](https://www.python.org/downloads/).
2. `pip` (viene con Python) y opcionalmente `virtualenv` o `venv` para crear un entorno virtual.
3. El archivo CSV de dataset: `netflix-titles (1).csv` (o `netflix_titles.csv`) — colócalo en la misma carpeta que `netflix_dashboard_app.py`.

---

## Archivos incluidos

* `netflix_dashboard_app.py` — script principal (Dash + Plotly + pandas). Single-file, listo para ejecutar.
* `README.md` — (este archivo) instrucciones.

> Opcional: si quieres desplegar en servicios como Heroku/Render, puedes añadir `requirements.txt` y `Procfile`. Más abajo hay una sección con ejemplo de `requirements.txt` y `Procfile`.

---

## Instalación rápida (recomendado: entorno virtual)

En Windows (PowerShell):

```powershell
cd "ruta\a\la\carpeta\del\proyecto"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install pandas plotly dash
```

En Linux / macOS (bash):

```bash
cd /ruta/a/la/carpeta/del/proyecto
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install pandas plotly dash
```

### Alternativa: instalar desde `requirements.txt`

Si prefieres instalar desde un archivo `requirements.txt` (ejemplo más abajo), ejecuta:

```bash
pip install -r requirements.txt
```

---

## Cómo ejecutar la aplicación

1. Asegúrate de que el CSV (`netflix-titles (1).csv`) esté en la misma carpeta que `netflix_dashboard_app.py`.
2. Ejecuta:

```bash
python netflix_dashboard_app.py
```

3. Abre tu navegador y ve a `http://127.0.0.1:8050`.

> Nota: si tu versión de Dash es reciente, el script detecta si debe usar `app.run` o `app.run_server` para mayor compatibilidad.

---

## Posibles errores y soluciones rápidas

* **`FileNotFoundError: No se encontró el dataset`**: Verifica que el CSV esté en la misma carpeta o cambia `CANDIDATE_PATHS` en el script con la ruta correcta.
* **`KeyError: La columna esperada '...' no existe`**: Abre el CSV y confirma las columnas. El script espera, al menos: `type`, `director`, `listed_in`, `title`. Si tu dataset tiene otros nombres, adapta las líneas donde se validan las columnas o renombra las columnas del CSV.
* **`dash.exceptions.ObsoleteAttributeException: app.run_server has been replaced by app.run`**: Esta versión del script ya maneja esto automáticamente. Si ves algo distinto, actualiza Dash: `pip install -U dash`.
* **Problemas de permisos en Windows**: Ejecuta PowerShell como Administrador si tienes problemas de instalación.

---

## Sugerencias de personalización (rápidas)

* Cambiar paleta de colores: modifica los `fig.update_layout(...)` en el script y estilos CSS inline en `header_style` y `card_style`.
* Agregar más visualizaciones: importa `plotly.express` y crea nuevas figuras `px.bar`, `px.line`, etc., y añádelas en el layout con `dcc.Graph(figure=...)`.
* Exportar a HTML: `fig.write_html('mi_grafico.html')` para crear versiones estáticas de cada gráfico.

---

## Despliegue (opcional)

### Requisitos para Heroku / Render

* Crea un `requirements.txt` y un `Procfile`.

Ejemplo de `requirements.txt` (sencillo):

```
pandas>=1.5
plotly>=5.0
dash>=2.0
```

Ejemplo de `Procfile` (Heroku - simplemente arranca el script con gunicorn):

```
web: gunicorn netflix_dashboard_app:app
```

> Nota: En Heroku puede que necesites adaptar `app.run`/`app.run_server` y usar `gunicorn` como servidor WSGI. Para Dash (que es Flask debajo), `gunicorn module:app.server` puede ser necesario en algunos setups. Ejemplo:

```
web: gunicorn "netflix_dashboard_app:app.server"
```

También puedes desplegar como sitio estático tomando `fig.write_html(...)` y subiendo los HTML generados.

---

## Variables de entorno y configuración

* `DEBUG` (opcional): si quieres evitar `debug=True` en producción, puedes definir una variable de entorno `DEBUG=False` y modificar el script para leerla.

Ejemplo en Linux:

```bash
export DEBUG=False
```

En Windows (PowerShell):

```powershell
$env:DEBUG='False'
```

---

## Checklist final antes de ejecutar

* [ ] Python 3.8+ instalado
* [ ] Entorno virtual activado (recomendado)
* [ ] Dependencias instaladas (`pandas`, `plotly`, `dash`)
* [ ] Dataset `netflix-titles (1).csv` en la carpeta del script
* [ ] Ejecutar `python netflix_dashboard_app.py` y abrir `http://127.0.0.1:8050`

---

## Soporte

Si encuentras errores, pega aquí el *traceback completo* y lo reviso. Si quieres, puedo generar también:

* `requirements.txt` con versiones fijadas.
* `Procfile` listo para Heroku/Render.
* Versión estática HTML de cada gráfico.
* Versión en Streamlit o React + Plotly para integración más fácil en páginas web.

---

