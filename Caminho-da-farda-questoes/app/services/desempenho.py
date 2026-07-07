from app.database.repository import obter_estatisticas


def carregar_desempenho(usuario_id):

    return obter_estatisticas(usuario_id)