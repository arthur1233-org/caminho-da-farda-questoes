def create_seeds(connection):

    cursor = connection.cursor()

    # =====================================
    # DISCIPLINAS
    # =====================================

    cursor.execute("SELECT COUNT(*) FROM disciplinas")

    if cursor.fetchone()[0] == 0:

        cursor.execute("""
            INSERT INTO disciplinas
            (nome, icone, ordem)

            VALUES
            ('Direito Penal Militar','⚖',1)
        """)

    # =====================================
    # MÓDULOS
    # =====================================

    cursor.execute("SELECT COUNT(*) FROM modulos")

    if cursor.fetchone()[0] == 0:

        cursor.execute("""
            INSERT INTO modulos
            (disciplina_id,nome,ordem)

            VALUES
            (1,'Parte Geral',1)
        """)

    # =====================================
    # ASSUNTOS
    # =====================================

    cursor.execute("SELECT COUNT(*) FROM assuntos")

    if cursor.fetchone()[0] == 0:

        assuntos = [

            "Aplicação da Lei Penal",
            "Crime Militar",
            "Imputabilidade Penal",
            "Concurso de Agentes",
            "Penas",
            "Extinção da Punibilidade",

        ]

        for ordem, assunto in enumerate(assuntos, start=1):

            cursor.execute("""

                INSERT INTO assuntos(
                    modulo_id,
                    nome,
                    ordem
                )

                VALUES (?,?,?)

            """, (

                1,
                assunto,
                ordem

            ))

    connection.commit()