# main.py
import base64
import random
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# Inicializa a aplicação FastAPI
app = FastAPI()

# --- Configuração do CORS ---
# Isso é crucial para permitir que seu aplicativo React Native
# se comunique com a sua API.
origins = ["*"]  # Permite todas as origens (para desenvolvimento)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos os métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todos os cabeçalhos
)

# --- Modelos de Dados ---
# Define a estrutura do JSON que esperamos receber no corpo da requisição.
# Isso garante que a requisição tenha o campo "image" com uma string.
class ImagePayload(BaseModel):
    image: str

# --- Endpoints da API ---

# Endpoint raiz para um teste rápido no navegador
@app.get("/")
def read_root():
    return {"message": "API de Tradução de Libras está no ar!"}

# Endpoint principal que recebe a imagem e retorna a tradução
@app.post("/")
async def translate_image(payload: ImagePayload):
    try:
        # Decodifica a imagem recebida em base64.
        # O app React Native envia a string, e nós a convertemos de volta para bytes.
        image_data = base64.b64decode(payload.image)

        # --- PONTO DE INTEGRAÇÃO DA IA ---
        # Aqui é onde você chamaria seu modelo de Machine Learning.
        # Você passaria `image_data` para o seu modelo, que processaria a imagem
        # e retornaria o texto correspondente.

        # Para simular, vamos retornar uma palavra aleatória de uma lista.
        possible_translations = ["Olá", "Mundo", "Tudo bem?", "Obrigado", "Sim", "Não"]
        translated_text = random.choice(possible_translations)
        
        print("Imagem recebida e processada com sucesso!")

        # Retorna a tradução em um formato JSON que o app espera.
        return {"translation": translated_text}

    except Exception as e:
        # Captura qualquer erro que possa ocorrer durante o processo
        print(f"Erro ao processar a imagem: {e}")
        return {"error": "Houve um problema ao processar a imagem."}, 500
