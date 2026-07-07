from datetime import datetime

from app.database.repository import (
    listar_questoes_assunto,
    buscar_questao_por_id,
    buscar_resposta_correta,
    listar_alternativas,
    registrar_resposta,
)

from app.utils.layout import (
    cabecalho,
    barra_progresso,
    rodape,
)


# =====================================
# SESSÃO
# =====================================

def iniciar_sessao(context, assunto_id):

    questoes = listar_questoes_assunto(assunto_id)

    context.user_data["sessao"] = {

        "assunto_id": assunto_id,

        "questoes": questoes,

        "indice": 0,

        "total": len(questoes),

        "respondidas": {},

        "acertos": 0,

        "erros": 0,

        "inicio": datetime.now(),

    }


def obter_sessao(context):

    return context.user_data.get("sessao")


def questao_ja_respondida(context, questao_id):

    sessao = obter_sessao(context)

    print("VERIFICANDO:", sessao["respondidas"])

    return questao_id in sessao["respondidas"]


def registrar_na_sessao(
    context,
    questao_id,
    resposta,
    acertou,
):

    sessao = obter_sessao(context)

    if questao_id in sessao["respondidas"]:

        print("QUESTÃO JÁ EXISTE")

        return False

    sessao["respondidas"][questao_id] = {

        "resposta": resposta,

        "acertou": acertou

    }

    if acertou:
        sessao["acertos"] += 1
    else:
        sessao["erros"] += 1

    print("RESPONDIDAS:", sessao["respondidas"])

    return True


# =====================================
# PROGRESSO
# =====================================

def obter_progresso(context):

    sessao = obter_sessao(context)

    atual = sessao["indice"] + 1

    total = sessao["total"]

    percentual = round((atual / total) * 100)

    return {

        "atual": atual,

        "total": total,

        "percentual": percentual,

        "respondidas": len(sessao["respondidas"]),

        "restantes": total - len(sessao["respondidas"])

    }


# =====================================
# TEXTO
# =====================================

def montar_texto_questao(context, questao, alternativas):

    progresso = obter_progresso(context)

    texto = cabecalho("📚 QUESTÕES")

    texto += (
        f"<b>Questão {progresso['atual']} de "
        f"{progresso['total']}</b>\n\n"
    )

    texto += barra_progresso(
        progresso["percentual"]
    )

    texto += "\n\n"

    texto += f"{questao['enunciado']}\n\n"

    for alternativa in alternativas:

        texto += (
            f"<b>{alternativa['letra']})</b> "
            f"{alternativa['texto']}\n\n"
        )

    texto += rodape()

    return texto


# =====================================
# QUESTÕES
# =====================================

def carregar_questao_atual(context):

    sessao = obter_sessao(context)

    questao_id = sessao["questoes"][sessao["indice"]]

    return {

        "questao": buscar_questao_por_id(questao_id),

        "alternativas": listar_alternativas(questao_id)

    }


def carregar_proxima_questao(context):

    sessao = obter_sessao(context)

    if sessao["indice"] >= sessao["total"] - 1:

        return None

    sessao["indice"] += 1

    return carregar_questao_atual(context)


def carregar_questao_anterior(context):

    sessao = obter_sessao(context)

    if sessao["indice"] == 0:

        return None

    sessao["indice"] -= 1

    return carregar_questao_atual(context)


# =====================================
# CORREÇÃO
# =====================================

def corrigir_resposta(usuario_id, questao_id, resposta):

    questao = buscar_questao_por_id(questao_id)

    correta = buscar_resposta_correta(questao_id)

    acertou = resposta == correta

    registrar_resposta(
        usuario_id,
        questao_id,
        resposta,
        acertou,
    )

    return {

        "acertou": acertou,

        "correta": correta,

        "comentario": questao["comentario"],

        "questao": questao,

    }