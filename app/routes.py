# app/routes.py
from dash import Input, Output, State, no_update
from .pages.login import render as login_page
from .pages.reset import render as reset_page
from .pages.internacoes import render as internacoes_page

ROUTES = {
    "/": login_page,
    "/login": login_page,
    "/reset": reset_page,
    "/internacoes": internacoes_page,
}

def register_callbacks(app):
    @app.callback(Output("page-content", "children"), Input("url", "pathname"))
    def render_page(pathname):
        view = ROUTES.get(pathname, login_page)
        return view(app)  # passa app para a página

    @app.callback(
        Output("url", "pathname"),
        Input("btn-entrar", "n_clicks"),
        State("inp-login", "value"),
        State("inp-senha", "value"),
        prevent_initial_call=True,
    )
    def on_login_click(n, login, senha):
        if n:
            return "/internacoes"
        return no_update
