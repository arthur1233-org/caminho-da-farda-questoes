from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)


def get_main_menu():

    keyboard = [
        [
            InlineKeyboardButton(
                "📚 Resolver Questões",
                callback_data="resolver"
            )
        ],
        [
            InlineKeyboardButton(
                "🎯 Simulados",
                callback_data="simulados"
            )
        ],
        [
            InlineKeyboardButton(
                "📊 Meu Desempenho",
                callback_data="desempenho"
            )
        ],
        [
            InlineKeyboardButton(
                "⭐ Favoritas",
                callback_data="favoritas"
            )
        ],
        [
            InlineKeyboardButton(
                "❌ Revisar Erros",
                callback_data="erros"
            )
        ],
        [
            InlineKeyboardButton(
                "⚙️ Configurações",
                callback_data="config"
            )
        ],
    ]

    return InlineKeyboardMarkup(keyboard)