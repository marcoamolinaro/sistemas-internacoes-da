import dash
import dash_bootstrap_components as dbc
from dash import html

def create_dash_app():
    external_stylesheets = [dbc.themes.BOOTSTRAP]
    app = dash.Dash(
        __name__,
        external_stylesheets=external_stylesheets,
        suppress_callback_exceptions=True,
        title="Sistema de Internações — Protótipo",
        update_title=None,
    )
    # layout totalmente vazio (página em branco)
    app.layout = html.Div()
    return app
