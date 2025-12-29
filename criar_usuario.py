import bcrypt
from db import conectar

print("INICIO DO SCRIPT")

con = conectar()
print("CONEXAO:", con)

if con is None:
    print("FALHA NA CONEXAO")
    exit()

cursor = con.cursor()
print("CURSOR OK")

username = "admin"
senha = "123456"

senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt())
print("HASH GERADO")

sql = "INSERT INTO usuarios (username, senha_hash) VALUES (%s, %s)"
cursor.execute(sql, (username, senha_hash))
print("INSERT EXECUTADO")

con.commit()
print("COMMIT OK")

cursor.close()
con.close()

print("USUARIO CRIADO")
