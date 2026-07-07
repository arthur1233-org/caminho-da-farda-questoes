from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from app.database.repository import listar_modulos


def get_modulos_menu(disciplina_id):

    keyboard = []

    modulos = listar_modulos(disciplina_id)

    for modulo in modulos:

        keyboard.append(
            [
                InlineKeyboardButton(
                    modulo["nome"],
                    callback_data=f"modulo:{modulo['id']}"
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