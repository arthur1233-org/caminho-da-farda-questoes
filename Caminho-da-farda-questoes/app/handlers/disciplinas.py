from telegram import Update
from telegram.ext import ContextTypes

from app.keyboards.disciplinas import get_disciplinas_menu


async def mostrar_disciplinas(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query

    await query.answer()

    await query.edit_message_text(
        text=(
            "📚 <b>Escolha a disciplina</b>\n\n"
            "Selecione uma das disciplinas abaixo."
        ),
        parse_mode="HTML",
        reply_markup=get_disciplinas_menu()
    )