from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)


def get_correcao_menu(questao_id):

    keyboard = [

        [
            InlineKeyboardButton(
                "➡ Próxima Questão",
                callback_data=f"proxima:{questao_id}"
            )
        ],

        [
            InlineKeyboardButton(
                "📚 Voltar aos Assuntos",
                callback_data="resolver"
            )
        ],

        [
            InlineKeyboardButton(
                "🏠 Menu Principal",
                callback_data="menu_principal"
            )
        ]

    ]

    return InlineKeyboardMarkup(keyboard)