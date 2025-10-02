# main.py

from fastapi import FastAPI

# Cria a instância do FastAPI
# Essa variável 'app' é o ponto central de interação da sua API
app = FastAPI()

# Define a rota (endpoint) para o caminho raiz ("/") com o método GET
@app.get("/")
def ola_mundo():
    # Retorna um dicionário Python. 
    # O FastAPI automaticamente o converte para JSON,
    # resultando em: {"mensagem": "Olá, API em Python!"}
    return {"mensagem": "Olá, API em Python!"}