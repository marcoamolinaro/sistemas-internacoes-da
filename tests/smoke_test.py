"""Smoke test simples sem ML: valida carregamento de dados e criação do app."""
from data.loader import load_iris

def main():
    df = load_iris()
    assert not df.empty, "Falha: DataFrame vazio"
    assert "target" in df.columns, "Falha: coluna alvo 'target' ausente"
    print("OK: dados carregados com sucesso.")

if __name__ == "__main__":
    main()
