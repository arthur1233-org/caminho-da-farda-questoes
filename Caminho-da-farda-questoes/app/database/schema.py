def create_schema(connection):

    cursor = connection.cursor()

    # =====================================
    # DISCIPLINAS
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS disciplinas(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        icone TEXT,
        ordem INTEGER DEFAULT 0

    )
    """)

    # =====================================
    # MÓDULOS
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS modulos(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        disciplina_id INTEGER NOT NULL,

        nome TEXT NOT NULL,

        ordem INTEGER DEFAULT 0,

        FOREIGN KEY(disciplina_id)
        REFERENCES disciplinas(id)

    )
    """)

    # =====================================
    # ASSUNTOS
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assuntos(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        modulo_id INTEGER NOT NULL,

        nome TEXT NOT NULL,

        ordem INTEGER DEFAULT 0,

        FOREIGN KEY(modulo_id)
        REFERENCES modulos(id)

    )
    """)

    # =====================================
    # QUESTÕES
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS questoes(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        assunto_id INTEGER NOT NULL,

        enunciado TEXT NOT NULL,

        comentario TEXT,

        FOREIGN KEY(assunto_id)
        REFERENCES assuntos(id)

    )
    """)

    # =====================================
    # ALTERNATIVAS
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alternativas(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        questao_id INTEGER NOT NULL,

        letra TEXT NOT NULL,

        texto TEXT NOT NULL,

        correta INTEGER DEFAULT 0,

        FOREIGN KEY(questao_id)
        REFERENCES questoes(id)

    )
    """)

    # =====================================
    # RESPOSTAS
    # =====================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS respostas(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        usuario_id INTEGER,

        questao_id INTEGER NOT NULL,

        resposta TEXT NOT NULL,

        acertou INTEGER NOT NULL,

        respondida_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(questao_id)
        REFERENCES questoes(id)

    )
    """)

    connection.commit()