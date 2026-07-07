from app.database.database import get_connection


def importar_questoes(questoes):

    connection = get_connection()

    cursor = connection.cursor()

    inseridas = 0

    for questao in questoes:

        # ==========================
        # DISCIPLINA
        # ==========================

        cursor.execute(
            "SELECT id FROM disciplinas WHERE nome=?",
            (questao["disciplina"],)
        )

        disciplina = cursor.fetchone()

        if disciplina is None:
            continue

        disciplina_id = disciplina["id"]

        # ==========================
        # MÓDULO
        # ==========================

        cursor.execute(
            """
            SELECT id
            FROM modulos
            WHERE disciplina_id=? AND nome=?
            """,
            (
                disciplina_id,
                questao["modulo"]
            )
        )

        modulo = cursor.fetchone()

        if modulo is None:
            continue

        modulo_id = modulo["id"]

        # ==========================
        # ASSUNTO
        # ==========================

        cursor.execute(
            """
            SELECT id
            FROM assuntos
            WHERE modulo_id=? AND nome=?
            """,
            (
                modulo_id,
                questao["assunto"]
            )
        )

        assunto = cursor.fetchone()

        if assunto is None:
            continue

        assunto_id = assunto["id"]

        # ==========================
        # QUESTÃO
        # ==========================

        cursor.execute(
            """
            INSERT INTO questoes(
                assunto_id,
                enunciado,
                comentario
            )
            VALUES(?,?,?)
            """,
            (
                assunto_id,
                questao["enunciado"],
                questao["comentario"]
            )
        )

        questao_id = cursor.lastrowid

        for letra in ["A", "B", "C", "D", "E"]:

            cursor.execute(
                """
                INSERT INTO alternativas(
                    questao_id,
                    letra,
                    texto,
                    correta
                )
                VALUES(?,?,?,?)
                """,
                (
                    questao_id,
                    letra,
                    questao[letra],
                    1 if questao["gabarito"] == letra else 0
                )
            )

        inseridas += 1

    connection.commit()

    connection.close()

    return inseridas