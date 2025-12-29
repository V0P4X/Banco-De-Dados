import bcrypt
from db import conectar

con = conectar()
cursor = con.cursor()

username = input("Username: ")
senha = input("Senha: ")

# verifica se usuário existe
sql = "SELECT senha_hash, tentativas, bloqueado FROM usuarios WHERE username = %s"
cursor.execute(sql, (username,))
resultado = cursor.fetchone()

def registrar_log(acao, risco):
    sql_log = """
    INSERT INTO logs_seguranca (username, acao, nivel_risco)
    VALUES (%s, %s, %s)
    """
    cursor.execute(sql_log, (username, acao, risco))
    con.commit()

if not resultado:
    print("❌ Usuário não encontrado")
    registrar_log("Tentativa com usuário inexistente", "ALTO")

else:
    senha_hash, tentativas, bloqueado = resultado

    if bloqueado:
        print("🚫 Usuário BLOQUEADO")
        registrar_log("Login em conta bloqueada", "ALTO")

    else:
        senha_hash = senha_hash if isinstance(senha_hash, bytes) else senha_hash.encode()

        if bcrypt.checkpw(senha.encode(), senha_hash):
            print("✅ Login autorizado")
            cursor.execute(
                "UPDATE usuarios SET tentativas = 0 WHERE username = %s",
                (username,)
            )
            registrar_log("Login realizado com sucesso", "BAIXO")

        else:
            tentativas += 1
            cursor.execute(
                "UPDATE usuarios SET tentativas = %s WHERE username = %s",
                (tentativas, username)
            )

            if tentativas >= 3:
                cursor.execute(
                    "UPDATE usuarios SET bloqueado = TRUE WHERE username = %s",
                    (username,)
                )
                print("🚫 Usuário BLOQUEADO por excesso de tentativas")
                registrar_log("Conta bloqueada por tentativas", "ALTO")
            else:
                print(f"❌ Senha incorreta ({tentativas}/3)")
                registrar_log("Senha incorreta", "MEDIO")

            con.commit()

cursor.close()
con.close()
