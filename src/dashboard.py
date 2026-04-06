from dash import Dash, dcc, html
import plotly.express as px
import pandas as pd

# ============================
# Cargar datos ya procesados
# ============================
df = pd.read_csv("../data/processed/ventas_limpias.csv")

# Asegurar orden correcto de meses
orden_meses = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

df["mes"] = pd.Categorical(df["mes"], categories=orden_meses, ordered=True)

# ============================
# Gráfico 1: Ventas por categoría
# ============================
df_categoria = df.groupby("categoria")["ingreso_total"].sum().reset_index()

fig_categoria = px.bar(
    df_categoria,
    x="categoria",
    y="ingreso_total",
    title="Ventas por Categoría"
)

# ============================
# Gráfico 2: Tendencia mensual
# ============================
df_mes = df.groupby("mes")["ingreso_total"].sum().reset_index().sort_values("mes")

fig_mes = px.line(
    df_mes,
    x="mes",
    y="ingreso_total",
    title="Tendencia de Ventas Mensuales"
)

# ============================
# Gráfico 3: Ventas por ciudad
# ============================
df_ciudad = df.groupby("ciudad")["ingreso_total"].sum().reset_index()

fig_ciudad = px.pie(
    df_ciudad,
    values="ingreso_total",
    names="ciudad",
    title="Distribución por Ciudad"
)

# ============================
# App Dash
# ============================
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Dashboard de Ventas - TechMarket"),

    html.Div([
        dcc.Graph(figure=fig_categoria),
    ]),

    html.Div([
        dcc.Graph(figure=fig_mes),
    ]),

    html.Div([
        dcc.Graph(figure=fig_ciudad),
    ])
])

# ============================
# Run
# ============================
if __name__ == "__main__":
    app.run(debug=True)