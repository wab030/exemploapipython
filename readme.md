Guia de Configuração do Backend em Python com FastAPI
Siga estes passos para configurar e rodar o servidor da sua API localmente.

Passo 1: Pré-requisitos
Certifique-se de que você tem o Python (versão 3.8 ou superior) instalado no seu computador.

Passo 2: Crie um Ambiente Virtual
É uma boa prática isolar as dependências do seu projeto. Abra o terminal ou prompt de comando na pasta onde você salvou os arquivos (main.py, requirements.txt) e execute:

# Cria um ambiente virtual chamado "venv"
python -m venv venv

Passo 3: Ative o Ambiente Virtual
No Windows:

.\venv\Scripts\activate

No macOS ou Linux:

source venv/bin/activate

Após ativar, você verá (venv) no início da linha do seu terminal.

Passo 4: Instale as Dependências
Com o ambiente ativado, instale todas as bibliotecas necessárias de uma vez com o seguinte comando:

pip install -r requirements.txt

Passo 5: Rode o Servidor da API
Agora, o momento da verdade! Use o uvicorn para iniciar o seu servidor.

uvicorn main:app --host 0.0.0.0 --port 8000 --reload

main:app: Diz ao uvicorn para procurar o objeto app no arquivo main.py.

--host 0.0.0.0: Muito importante! Faz o servidor ficar acessível por outros dispositivos na sua rede local (como seu celular ou emulador), não apenas pelo seu próprio computador.

--port 8000: Define a porta que o servidor vai usar.

--reload: Reinicia o servidor automaticamente sempre que você fizer uma alteração no código. Ótimo para desenvolvimento!

Próximos Passos
Com o servidor rodando, você pode abrir o navegador e ir para http://127.0.0.1:8000. Você deverá ver a mensagem: {"message":"API de Tradução de Libras está no ar!"}.

Agora, pegue o endereço de IP local da sua máquina e substitua o localhost no seu aplicativo React Native, como discutimos anteriormente.

Seu app deverá começar a se comunicar com o seu backend!

Quando você estiver pronto para integrar seu modelo de IA, o local para fazer isso está claramente marcado no arquivo main.py.