from app.database.database import get_connection


# =====================================
# DISCIPLINAS
# =====================================

def listar_disciplinas():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM disciplinas
        ORDER BY ordem
    """)

    dados = cursor.fetchall()

    connection.close()

    return dados


# =====================================
# MÓDULOS
# =====================================

def listar_modulos(disciplina_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM modulos
        WHERE disciplina_id=?
        ORDER BY ordem
    """, (disciplina_id,))

    dados = cursor.fetchall()

    connection.close()

    return dados


# =====================================
# ASSUNTOS
# =====================================

def listar_assuntos(modulo_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM assuntos
        WHERE modulo_id=?
        ORDER BY ordem
    """, (modulo_id,))

    dados = cursor.fetchall()

    connection.close()

    return dados


# =====================================
# QUESTÕES
# =====================================

def listar_questoes_assunto(assunto_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id
        FROM questoes
        WHERE assunto_id=?
        ORDER BY id
    """, (assunto_id,))

    dados = cursor.fetchall()

    connection.close()

    return [linha["id"] for linha in dados]


def buscar_questao_por_id(questao_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM questoes
        WHERE id=?
    """, (questao_id,))

    questao = cursor.fetchone()

    connection.close()

    return questao


# =====================================
# ALTERNATIVAS
# =====================================

def listar_alternativas(questao_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM alternativas
        WHERE questao_id=?
        ORDER BY letra
    """, (questao_id,))

    dados = cursor.fetchall()

    connection.close()

    return dados


def buscar_resposta_correta(questao_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT letra
        FROM alternativas
        WHERE questao_id=?
        AND correta=1
    """, (questao_id,))

    resposta = cursor.fetchone()

    connection.close()

    return resposta["letra"] if resposta else None


# =====================================
# RESPOSTAS
# =====================================

def registrar_resposta(usuario_id, questao_id, resposta, acertou):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO respostas(
            usuario_id,
            questao_id,
            resposta,
            acertou
        )
        VALUES(?,?,?,?)
    """, (
        usuario_id,
        questao_id,
        resposta,
        int(acertou)
    ))

    connection.commit()

    connection.close()


# =====================================
# ESTATÍSTICAS
# =====================================

def obter_estatisticas(usuario_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) total,
            SUM(CASE WHEN acertou=1 THEN 1 ELSE 0 END) acertos,
            SUM(CASE WHEN acertou=0 THEN 1 ELSE 0 END) erros
        FROM respostas
        WHERE usuario_id=?
    """, (usuario_id,))

    dados = cursor.fetchone()

    connection.close()

    total = dados["total"] or 0
    acertos = dados["acertos"] or 0
    erros = dados["erros"] or 0

    percentual = round(acertos * 100 / total) if total else 0

    return {
        "total": total,
        "acertos": acertos,
        "erros": erros,
        "percentual": percentual,
    }