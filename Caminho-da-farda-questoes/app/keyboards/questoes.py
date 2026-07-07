from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)


def get_questao_menu(questao_id):

    keyboard = [

        [
            InlineKeyboardButton("🇦", callback_data=f"resp:{questao_id}:A"),
            InlineKeyboardButton("🇧", callback_data=f"resp:{questao_id}:B"),
        ],

        [
            InlineKeyboardButton("🇨", callback_data=f"resp:{questao_id}:C"),
            InlineKeyboardButton("🇩", callback_data=f"resp:{questao_id}:D"),
        ],

        [
            InlineKeyboardButton("🇪", callback_data=f"resp:{questao_id}:E"),
        ],

        [
            InlineKeyboardButton(
                "⬅ Anterior",
                callback_data=f"anterior:{questao_id}"
            ),

            InlineKeyboardButton(
                "➡ Próxima",
                callback_data=f"proxima:{questao_id}"
            ),
        ],

        [
            InlineKeyboardButton(
                "📚 Assuntos",
                callback_data="resolver"
            )
        ]

    ]

    return InlineKeyboardMarkup(keyboard)