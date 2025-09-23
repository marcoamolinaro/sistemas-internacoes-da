# Teste simples para verificar se o logo está acessível via HTTP
import requests

url = "http://127.0.0.1:8050/assets/logo.png"
try:
    response = requests.get(url)
    if response.status_code == 200:
        print("Logo acessível: OK")
    else:
        print(f"Logo não acessível. Status: {response.status_code}")
except Exception as e:
    print(f"Erro ao acessar o logo: {e}")
