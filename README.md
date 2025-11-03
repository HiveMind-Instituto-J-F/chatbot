#  Timelean Chatbot

## Visão geral
Chatbot baseado em FastAPI com frontend simples em HTML. O script `backend/start_chatbot.py` automatiza o processo de criação do ambiente e execução.

## Arquivos principais
- `backend/main.py` — backend em FastAPI.
- `backend/start_chatbot.py` — script de automação (ajuste caminhos antes de rodar).
- `frontend/index.html` — interface do chatbot.

## Dependências
- fastapi
- uvicorn
- requests
- python-dotenv
- pydantic

## Configuração
1. Ajuste os caminhos no `backend/start_chatbot.py`, principalmente `PROJECT_ROOT` e `VENV_PATH`.
2. Crie um `.env` no backend com sua chave de API (`GOOGLE_API_KEY=...`).
3. Crie o ambiente e instale pacotes:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn python-dotenv requests pydantic
```

## Execução manual
```bash
cd backend
uvicorn main:app --reload --port 8000
```

Abra `frontend/index.html` no navegador.

## Observações
Para funcionar, **basta ajustar os caminhos no `start_chatbot.py`**.


#  Ciencia de Dados

## Visão geral
Projeto simples para busca e filtragem de notícias (arquivo `Noticias.py`) e um script de integração/migração (arquivo `RPA.py`). 
Também existe um arquivo de log `log_cron.txt` que registra saídas quando os scripts são executados via cron.

## Arquivos principais
- `Noticias.py` — coleta feeds RSS (usa `feedparser`), filtra por empresas e palavras-chave e exibe resultados.
- `RPA.py` — faz integração/migração entre bancos (usa `psycopg2` e `hashlib`).
- `log_cron.txt` — contém saídas/erros gerados quando os scripts foram executados pelo cron.

## Bibliotecas / Tecnologias usadas
- feedparser
- psycopg2
- hashlib
- datetime

## Instalação e execução
```bash
cd /caminho/para/Ciencia\ de\ dados
python3 -m venv .venv
source .venv/bin/activate
pip install feedparser psycopg2-binary
python Noticias.py
python RPA.py
```

## Execução automática com cron
Edite o cron com `crontab -e` e adicione, por exemplo:

```cron
0 * * * * cd /caminho/para/Ciencia\ de\ dados && /bin/bash -lc 'source .venv/bin/activate && python Noticias.py >> cron_Noticias.log 2>&1'
30 2 * * * cd /caminho/para/Ciencia\ de\ dados && /bin/bash -lc 'source .venv/bin/activate && python RPA.py >> cron_RPA.log 2>&1'
```

Verifique os logs e garanta que o ambiente virtual esteja ativado corretamente.
