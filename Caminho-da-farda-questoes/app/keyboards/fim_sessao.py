from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)


def get_fim_sessao_menu():

    keyboard = [

        [

            InlineKeyboardButton(
                "🔄 Refazer Assunto",
                callback_data="refazer_assunto"
            )

        ],

        [

            InlineKeyboardButton(
                "📚 Escolher Outro Assunto",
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