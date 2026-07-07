from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from app.database.repository import listar_assuntos


def get_assuntos_menu(modulo_id):

    keyboard = []

    assuntos = listar_assuntos(modulo_id)

    for assunto in assuntos:

        keyboard.append(
            [
                InlineKeyboardButton(
                    assunto["nome"],
                    callback_data=f"assunto:{assunto['id']}"
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                "⬅ Voltar",
                callback_data="resolver"
            )
        ]
    )

    return InlineKeyboardMarkup(keyboard)