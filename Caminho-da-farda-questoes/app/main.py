import logging

from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
)

from app.config import BOT_TOKEN
from app.database.database import get_connection
from app.database.schema import create_schema
from app.database.seeds import create_seeds
from app.handlers.callback import callback_handler
from app.handlers.start import start


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)


def main():

    # Inicializa o banco
    connection = get_connection()

    create_schema(connection)

    create_seeds(connection)

    connection.close()

    # Inicializa o bot
    application = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .build()
    )

    application.add_handler(
        CommandHandler(
            "start",
            start
        )
    )

    application.add_handler(
        CallbackQueryHandler(
            callback_handler
        )
    )

    print("🚔 Caminho da Farda iniciado com sucesso!")

    application.run_polling()


if __name__ == "__main__":
    main()