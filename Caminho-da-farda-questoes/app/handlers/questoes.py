from telegram import Update
from telegram.ext import ContextTypes

from app.keyboards.assuntos import get_assuntos_menu
from app.keyboards.correcao import get_correcao_menu
from app.keyboards.fim_sessao import get_fim_sessao_menu
from app.keyboards.modulos import get_modulos_menu
from app.keyboards.questoes import get_questao_menu

from app.services.questoes import (
    iniciar_sessao,
    registrar_na_sessao,
    questao_ja_respondida,
    carregar_questao_atual,
    carregar_proxima_questao,
    carregar_questao_anterior,
    corrigir_resposta,
    montar_texto_questao,
    obter_sessao,
)

from app.services.sessao import montar_resumo_sessao


async def disciplina_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    disciplina_id = int(query.data.split(":")[1])

    await query.edit_message_text(
        text="📚 Escolha o módulo:",
        reply_markup=get_modulos_menu(disciplina_id)
    )


async def modulo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    modulo_id = int(query.data.split(":")[1])

    await query.edit_message_text(
        text="📖 Escolha o assunto:",
        reply_markup=get_assuntos_menu(modulo_id)
    )


async def iniciar_assunto(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    assunto_id: int,
):

    query = update.callback_query

    iniciar_sessao(
        context,
        assunto_id
    )

    dados = carregar_questao_atual(context)

    if dados is None:

        await query.edit_message_text(
            "Nenhuma questão cadastrada."
        )

        return

    await query.edit_message_text(
        text=montar_texto_questao(
            context,
            dados["questao"],
            dados["alternativas"],
        ),
        parse_mode="HTML",
        reply_markup=get_questao_menu(
            dados["questao"]["id"]
        )
    )


async def assunto_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    assunto_id = int(update.callback_query.data.split(":")[1])

    await iniciar_assunto(
        update,
        context,
        assunto_id,
    )


async def proxima_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    dados = carregar_proxima_questao(context)

    if dados is None:

        sessao = obter_sessao(context)

        await query.edit_message_text(
            text=montar_resumo_sessao(sessao),
            parse_mode="HTML",
            reply_markup=get_fim_sessao_menu()
        )

        return

    await query.edit_message_text(
        text=montar_texto_questao(
            context,
            dados["questao"],
            dados["alternativas"],
        ),
        parse_mode="HTML",
        reply_markup=get_questao_menu(
            dados["questao"]["id"]
        )
    )


async def anterior_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    dados = carregar_questao_anterior(context)

    if dados is None:

        await query.answer(
            "Esta é a primeira questão.",
            show_alert=True
        )

        return

    await query.edit_message_text(
        text=montar_texto_questao(
            context,
            dados["questao"],
            dados["alternativas"],
        ),
        parse_mode="HTML",
        reply_markup=get_questao_menu(
            dados["questao"]["id"]
        )
    )


async def resposta_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    _, questao_id, resposta = query.data.split(":")

    questao_id = int(questao_id)

    # ===========================================
    # NÃO PERMITE RESPONDER DUAS VEZES
    # ===========================================

    if questao_ja_respondida(context, questao_id):

        await query.answer(
            "Você já respondeu esta questão nesta sessão.",
            show_alert=True
        )

        return

    resultado = corrigir_resposta(
        usuario_id=query.from_user.id,
        questao_id=questao_id,
        resposta=resposta,
    )

    registrar_na_sessao(
        context=context,
        questao_id=questao_id,
        resposta=resposta,
        acertou=resultado["acertou"],
    )

    sessao = obter_sessao(context)

    texto = (
        "🚔 <b>CAMINHO DA FARDA</b>\n\n"

        "📚 <b>Sessão Atual</b>\n\n"

        f"✅ Acertos: {sessao['acertos']}\n"

        f"❌ Erros: {sessao['erros']}\n"

        f"📝 Respondidas: {len(sessao['respondidas'])}\n"

        f"📌 Restantes: {sessao['total'] - len(sessao['respondidas'])}\n\n"
    )

    if resultado["acertou"]:

        texto += "✅ <b>Resposta Correta!</b>\n\n"

    else:

        texto += (
            "❌ <b>Resposta Incorreta!</b>\n\n"

            f"<b>Gabarito:</b> {resultado['correta']}\n\n"
        )

    texto += resultado["comentario"]

    await query.edit_message_text(
        text=texto,
        parse_mode="HTML",
        reply_markup=get_correcao_menu(
            questao_id
        )
    )