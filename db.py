import mysql.connector

def conectar():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="appuser",
            password="app123",
            database="banco_seguro"
        )
        print("✅ Conectado ao MySQL")
        return conexao

    except mysql.connector.Error as erro:
        print("❌ Erro ao conectar:", erro)
        return None
