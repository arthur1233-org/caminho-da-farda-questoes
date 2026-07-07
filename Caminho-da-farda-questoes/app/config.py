import os
from pathlib import Path

from dotenv import load_dotenv

# Caminho da raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Carrega o arquivo .env
load_dotenv(BASE_DIR / ".env")

# Token do Bot
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError(
        "BOT_TOKEN não encontrado no arquivo .env"
    )