from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

from app.database.repository import listar_disciplinas


def get_disciplinas_menu():

    keyboard = []

    disciplinas = listar_disciplinas()

    for disciplina in disciplinas:

        keyboard.append(
            [
                InlineKeyboardButton(
                    f"{disciplina['icone']} {disciplina['nome']}",
                    callback_data=f"disciplina:{disciplina['id']}"
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                "⬅ Voltar",
                callback_data="menu_principal"
            )
        ]
    )

    return InlineKeyboardMarkup(keyboard)