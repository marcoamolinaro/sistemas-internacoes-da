# app/pages/login.py
import dash_bootstrap_components as dbc
from dash import html, dcc

def render(app):
    logo_url = app.get_asset_url("logo.png")  # ✅ forma robusta

    return dbc.Container(
        [
            # topo com logo + nome do sistema
            dbc.Row(
                dbc.Col(
                    [
                        html.Img(src=logo_url, style={"maxHeight": "72px"}),  # usa asset_url
                        html.H2("Sistema de Internações D&A", className="mt-3 mb-4"),
                    ],
                    width=12, className="text-center",
                ),
                className="mt-4 mb-2",
                justify="center",
            ),

            # formulário de login
            dbc.Row(
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.Label("Login", className="form-label"),
                                dbc.Input(id="inp-login", type="text", placeholder="Digite seu login"),

                                html.Label("Senha", className="form-label mt-3"),
                                dbc.Input(id="inp-senha", type="password", placeholder="Digite sua senha"),

                                # link "Esqueceu sua senha"
                                html.Div(
                                    dcc.Link(
                                        "Esqueceu sua senha clique aqui",
                                        href="/reset",
                                        id="link-reset",
                                        className="small",
                                    ),
                                    className="mt-3",
                                ),

                                # botão ENTRAR
                                dbc.Button(
                                    "ENTRAR",
                                    id="btn-entrar",
                                    color="primary",
                                    className="mt-3 w-100",
                                    n_clicks=0,
                                ),
                            ]
                        ),
                        className="shadow-sm",
                    ),
                    xs=12, sm=10, md=8, lg=5, xl=4,
                ),
                justify="center",
            ),
        ],
        fluid=True,
        className="py-4",
    )
