from telegram import Update
from telegram.ext import ContextTypes

from app.database.catalogo import CATALOGO
from app.keyboards.assuntos import get_assuntos_menu


async def mostrar_assuntos(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    disciplina_id: str
):

    query = update.callback_query

    disciplina = CATALOGO.get(disciplina_id)

    if not disciplina:

        await query.edit_message_text(
            "Disciplina não encontrada."
        )
        return

    await query.edit_message_text(
        text=(
            f"{disciplina['nome']}\n\n"
            "Escolha um assunto:"
        ),
        reply_markup=get_assuntos_menu(disciplina_id)
    )