import os
import glob
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

CANDIDATE_PATHS = [
    '/mnt/data/netflix-titles (1).csv',
    './netflix-titles (1).csv',
    './netflix-titles.csv',
    './netflix_titles.csv',
]

def find_dataset():
    for p in CANDIDATE_PATHS:
        if os.path.exists(p):
            return p
    # glob search
    for p in glob.glob('./*netflix*.csv'):
        return p
    raise FileNotFoundError('No se encontró el dataset. Coloque el CSV en el mismo directorio o actualice CANDIDATE_PATHS.')

DATA_PATH = find_dataset()
print(f"Cargando dataset desde: {DATA_PATH}")

df = pd.read_csv(DATA_PATH)
for col in ['type','director','listed_in','title']:
    if col not in df.columns:
        raise KeyError(f"La columna esperada '{col}' no existe en el CSV. Columnas encontradas: {list(df.columns)}")

df['type'] = df['type'].str.strip()

# -----------------------------
# 1) Top 10 directores (contar múltiples directores separados por coma)
# -----------------------------
directors_series = df['director'].fillna('Unknown').str.split(',').explode().str.strip()
top10_directors = directors_series.value_counts().head(10).reset_index()
top10_directors.columns = ['director','count']

fig_top10_directors = px.bar(
    top10_directors.sort_values('count', ascending=True),
    x='count', y='director',
    orientation='h',
    title='Top 10 directores con más títulos en Netflix',
    labels={'count':'Cantidad de títulos','director':'Director'}
)
fig_top10_directors.update_layout(margin=dict(l=120, r=20, t=60, b=40))

# -----------------------------
# 2) Comparativa Series vs Películas
# -----------------------------
type_counts = df['type'].value_counts().rename_axis('type').reset_index(name='count')
fig_type = px.pie(
    type_counts,
    names='type',
    values='count',
    title='Distribución: Series vs Películas',
    hole=0.4
)
fig_type.update_traces(textposition='inside', textinfo='percent+label')

# -----------------------------
# 3) Top 5 'listed_in' con más títulos y comparativa series vs películas
# -----------------------------
listed_exploded = df.assign(listed_in=df['listed_in'].fillna('Unknown').str.split(',')).explode('listed_in')
listed_exploded['listed_in'] = listed_exploded['listed_in'].str.strip()

top5_listed = listed_exploded['listed_in'].value_counts().head(5).index.tolist()

genre_type_counts = (
    listed_exploded[listed_exploded['listed_in'].isin(top5_listed)]
    .groupby(['listed_in','type'])
    .size()
    .reset_index(name='count')
)

genre_totals = listed_exploded[listed_exploded['listed_in'].isin(top5_listed)]['listed_in'].value_counts()
ordered_categories = genre_totals.loc[top5_listed].index.tolist()

fig_genres = px.bar(
    genre_type_counts,
    x='listed_in',
    y='count',
    color='type',
    category_orders={'listed_in': ordered_categories},
    barmode='group',
    title='Top 5 categorías (listed_in) — Series vs Películas',
    labels={'listed_in':'Categoría','count':'Cantidad'}
)
fig_genres.update_layout(margin=dict(l=40, r=20, t=60, b=80))

# -----------------------------
# 4) Dash app - Layout
# -----------------------------
app = Dash(__name__)
app.title = 'Netflix Dashboard'

header_style = {
    'background': 'linear-gradient(90deg, #0f172a, #0ea5a4)',
    'padding': '22px',
    'color': 'white',
    'borderRadius': '8px',
    'marginBottom': '20px',
}

card_style = {
    'background': 'white',
    'padding': '12px',
    'borderRadius': '8px',
    'boxShadow': '0 2px 6px rgba(0,0,0,0.12)',
}

app.layout = html.Div([
    html.Div([
        html.H1('Netflix — Dashboard de Análisis', style={'margin':0}),
        html.P('Análisis rápido: directores, comparación Series vs Películas y categorías (listed_in).', style={'margin':0, 'opacity':0.9}),
    ], style=header_style),

    html.Div([
        html.Div([html.Div([dcc.Graph(figure=fig_top10_directors)], style=card_style)], style={'flex':1, 'marginRight': '12px'}),
        html.Div([html.Div([dcc.Graph(figure=fig_type)], style=card_style)], style={'width':'360px'}),
    ], style={'display':'flex', 'alignItems':'flex-start', 'marginBottom':'20px'}),

    html.Div([html.Div([dcc.Graph(figure=fig_genres)], style=card_style)], style={'marginBottom':'20px'}),

    html.Div([
        html.Div([
            html.Div([
                html.H3('Top 10 Directores', style={'marginTop':0}),
                html.Ol([html.Li(f"{row['director']} — {row['count']} títulos") for _, row in top10_directors.iterrows()])
            ], style=card_style)
        ], style={'flex':1, 'marginRight':'12px'}),

        html.Div([
            html.Div([
                html.H3('Datos rápidos', style={'marginTop':0}),
                html.P(f"Total títulos en dataset: {len(df)}"),
                html.P(f"Año más antiguo (release_year): {int(df['release_year'].min()) if 'release_year' in df.columns else 'N/A'}"),
                html.P('Nota: los directores con múltiples nombres separados por coma cuentan como individuales.')
            ], style=card_style)
        ], style={'width':'320px'})

    ], style={'display':'flex', 'alignItems':'flex-start', 'marginBottom':'30px'}),

    html.Footer('Generado con Dash + Plotly — Personalízalo cambiando colores y estilos en el archivo.', style={'textAlign':'center', 'opacity':0.7, 'paddingBottom':'16px'})
], style={'fontFamily':'Inter, system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial', 'padding':'18px', 'background':'#f6f9fc'})

# -----------------------------
# Run server
# -----------------------------
if __name__ == '__main__':
    if hasattr(app, 'run'):
        app.run(debug=True)
    else:
        app.run_server(debug=True)