from telegram import Update
from telegram.ext import ContextTypes

from app.handlers.menu import ROUTES
from app.handlers.questoes import (
    disciplina_handler,
    modulo_handler,
    assunto_handler,
    iniciar_assunto,
    proxima_handler,
    anterior_handler,
    resposta_handler,
)

from app.keyboards.main_menu import get_main_menu
from app.services.desempenho import carregar_desempenho


async def callback_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):

    query = update.callback_query

    await query.answer()

    # ==============================
    # MENU
    # ==============================

    if query.data in ROUTES:

        await ROUTES[query.data](
            update,
            context
        )

        return

    # ==============================
    # REFAZER ASSUNTO
    # ==============================

    if query.data == "refazer_assunto":

        if "sessao" not in context.user_data:

            await query.answer(
                "Sessão não encontrada.",
                show_alert=True
            )

            return

        await iniciar_assunto(
            update,
            context,
            context.user_data["sessao"]["assunto_id"],
        )

        return

    # ==============================
    # DISCIPLINA
    # ==============================

    if query.data.startswith("disciplina:"):

        await disciplina_handler(
            update,
            context
        )

        return

    # ==============================
    # MÓDULO
    # ==============================

    if query.data.startswith("modulo:"):

        await modulo_handler(
            update,
            context
        )

        return

    # ==============================
    # ASSUNTO
    # ==============================

    if query.data.startswith("assunto:"):

        await assunto_handler(
            update,
            context
        )

        return

    # ==============================
    # PRÓXIMA
    # ==============================

    if query.data.startswith("proxima:"):

        await proxima_handler(
            update,
            context
        )

        return

    # ==============================
    # ANTERIOR
    # ==============================

    if query.data.startswith("anterior:"):

        await anterior_handler(
            update,
            context
        )

        return

    # ==============================
    # RESPOSTA
    # ==============================

    if query.data.startswith("resp:"):

        await resposta_handler(
            update,
            context
        )

        return

    # ==============================
    # DESEMPENHO
    # ==============================

    if query.data == "desempenho":

        dados = carregar_desempenho(
            query.from_user.id
        )

        texto = (
            "📊 <b>MEU DESEMPENHO</b>\n\n"
            f"✅ Acertos: {dados['acertos']}\n"
            f"❌ Erros: {dados['erros']}\n"
            f"📝 Respondidas: {dados['total']}\n\n"
            f"🎯 Aproveitamento: {dados['percentual']}%"
        )

        await query.edit_message_text(
            text=texto,
            parse_mode="HTML",
            reply_markup=get_main_menu()
        )

        return

    await query.edit_message_text(
        "⚠️ Opção ainda não implementada."
    )