import mysql.connector
import os
from dotenv import load_dotenv


load_dotenv()
def conectar():
    try:
        conexao = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_DATABASE")
        )
        return conexao
    except mysql.connector.Error as erro:
        print(f"Erro na conexão. Erro: {erro}")
        return None
