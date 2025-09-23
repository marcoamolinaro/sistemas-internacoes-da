# app/pages/internacoes.py
import dash_bootstrap_components as dbc
from dash import html

def render(app):
    return dbc.Container(
        [
            dbc.Row(
                dbc.Col(
                    [
                        html.H3("SISTEMA DE INTERNAÇÕES D&A - INTERNAÇÕES", className="text-center mt-5"),
                        dbc.ButtonGroup(
                            [
                                dbc.Button("VOLTAR", href="/login", color="secondary", outline=True, className="me-2"),
                                dbc.Button("SAIR", href="/login", color="dark"),
                            ],
                            className="mt-4 d-flex justify-content-center",
                        ),
                    ],
                    width=12,
                ),
                justify="center",
            )
        ],
        fluid=True,
        className="py-4",
    )
