import sqlite3
import pandas as pd

DATABASE_NAME = "censoescolar.db"
CAMINHO_INSTITUICOES = "data/microdados_ed_basica_2024.csv"
SCHEMA_FILE = "schema.sql"

CHUNK_SIZE = 50000

COLUNAS = [
    "CO_ENTIDADE", "NO_ENTIDADE", "CO_REGIAO", "NO_REGIAO",
    "CO_UF", "NO_UF", "CO_MUNICIPIO",
    "QT_MAT_BAS", "QT_MAT_PROF", "QT_MAT_EJA", "QT_MAT_ESP",
    "QT_MAT_FUND", "QT_MAT_INF", "QT_MAT_MED",
    "QT_MAT_ZR_NA", "QT_MAT_ZR_RUR", "QT_MAT_ZR_URB"
]

def create_tables():
    print("Iniciando criação do banco de dados...")
    conn = sqlite3.connect(DATABASE_NAME)

    with open(SCHEMA_FILE, encoding="utf-8") as f:
        conn.executescript(f.read())

    print("Inserindo instituições do CSV...")

    for chunk in pd.read_csv(
        CAMINHO_INSTITUICOES,
        sep=";",
        encoding="latin1",
        usecols=COLUNAS,
        chunksize=CHUNK_SIZE
    ):
        chunk_nordeste = chunk[chunk["CO_REGIAO"] == 2] # => Numero 2 é a região nordeste

        chunk_nordeste.to_sql(
            "tb_instituicao",
            conn,
            if_exists="append",
            index=False,
            method="multi"
        )

    conn.commit()
    conn.close()
    print("Migração concluída!")

if __name__ == "__main__":
    create_tables()
