LINHA = "━━━━━━━━━━━━━━━━━━━━━━"


def cabecalho(
    titulo: str,
    subtitulo: str | None = None,
) -> str:

    texto = (
        f"{LINHA}\n"
        f"🚔 <b>CAMINHO DA FARDA</b>\n"
        f"{LINHA}\n\n"
        f"<b>{titulo}</b>"
    )

    if subtitulo:
        texto += f"\n{subtitulo}"

    texto += "\n\n"

    return texto


def barra_progresso(percentual: int) -> str:

    percentual = max(0, min(percentual, 100))

    blocos = 10

    preenchidos = round(percentual / 10)

    barra = "█" * preenchidos

    barra += "░" * (blocos - preenchidos)

    return f"{barra} {percentual}%"


def rodape():

    return f"\n{LINHA}"