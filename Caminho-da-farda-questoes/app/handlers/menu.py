from telegram import Update
from telegram.ext import ContextTypes

from app.handlers.disciplinas import mostrar_disciplinas
from app.keyboards.main_menu import get_main_menu


async def mostrar_menu_principal(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):

    query = update.callback_query

    await query.answer()

    await query.edit_message_text(
        text=(
            "🚔 CAMINHO DA FARDA\n\n"
            "Bem-vindo ao Sistema de Questões.\n\n"
            "Escolha uma opção:"
        ),
        reply_markup=get_main_menu()
    )


ROUTES = {
    "menu_principal": mostrar_menu_principal,
    "resolver": mostrar_disciplinas,
}