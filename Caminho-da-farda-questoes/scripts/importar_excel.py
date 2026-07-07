from pathlib import Path
import csv
import sys

sys.path.append(".")

from app.services.importacao import importar_csv


ARQUIVO = Path("questoes.csv")


def main():

    if not ARQUIVO.exists():

        print("Arquivo questoes.csv não encontrado.")

        return

    with open(
        ARQUIVO,
        encoding="utf-8-sig",
        newline=""
    ) as arquivo:

        leitor = csv.DictReader(arquivo)

        questoes = list(leitor)

    total = importar_csv(questoes)

    print()

    print("=" * 50)
    print("CAMINHO DA FARDA")
    print("=" * 50)
    print()

    print(f"{total} questões importadas com sucesso.")

    print()


if __name__ == "__main__":
    main()