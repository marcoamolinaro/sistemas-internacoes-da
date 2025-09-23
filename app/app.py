# app/app.py
import dash
import dash_bootstrap_components as dbc
from dash import html, dcc
from pathlib import Path

from .routes import register_callbacks

def create_dash_app():
    external_stylesheets = [dbc.themes.BOOTSTRAP]

    # 👇 aponta a pasta assets da RAIZ do projeto
    ROOT = Path(__file__).resolve().parents[1]  # .../<raiz-do-projeto>
    ASSETS_DIR = ROOT / "assets"

    app = dash.Dash(
        __name__,
        external_stylesheets=external_stylesheets,
        suppress_callback_exceptions=True,
        title="Sistema de Internações — Protótipo",
        update_title=None,
        assets_folder=str(ASSETS_DIR),   # <— caminho absoluto da pasta assets
        assets_url_path="/assets",       # <— URL pública (mantém /assets/...)
    )

    app.layout = dbc.Container(
        [dcc.Location(id="url"), html.Div(id="page-content")],
        fluid=True,
        className="p-0",
    )

    register_callbacks(app)
    return app
