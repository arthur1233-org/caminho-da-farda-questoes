from datetime import datetime


def montar_resumo_sessao(sessao):

    tempo = datetime.now() - sessao["inicio"]

    minutos = int(tempo.total_seconds() // 60)

    segundos = int(tempo.total_seconds() % 60)

    respondidas = len(sessao["respondidas"])

    acertos = sessao["acertos"]

    erros = sessao["erros"]

    percentual = 0

    if respondidas:

        percentual = round((acertos / respondidas) * 100)

    texto = (
        "🎉 <b>SESSÃO FINALIZADA</b>\n\n"

        "━━━━━━━━━━━━━━━━━━━━━━\n\n"

        f"📝 Respondidas: {respondidas}\n"

        f"✅ Acertos: {acertos}\n"

        f"❌ Erros: {erros}\n"

        f"🎯 Aproveitamento: {percentual}%\n"

        f"⏱ Tempo: {minutos}m {segundos}s\n\n"

        "Parabéns pelos estudos! 🚔"
    )

    return texto