import pandas as pd
from ucimlrepo import fetch_ucirepo

def load_iris() -> pd.DataFrame:
    """Carrega o dataset Iris (ID=53) do UC Irvine ML Repo e retorna um DataFrame.
    Coluna-alvo será chamada de 'target'."""
    iris = fetch_ucirepo(id=53)  # Iris
    X = iris.data.features
    y = iris.data.targets

    # Normaliza a coluna alvo para uma série simples chamada 'target'
    if hasattr(y, "columns") and len(y.columns) == 1:
        y = y.iloc[:, 0]
    y = y.rename("target")
    df = pd.concat([X, y], axis=1)
    return df
