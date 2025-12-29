from db import conectar

con = conectar()
cursor = con.cursor()

cursor.execute("""
SELECT username, acao, nivel_risco, data_hora
FROM logs_seguranca
ORDER BY data_hora DESC
""")

logs = cursor.fetchall()

print("\n📊 LOGS DE SEGURANÇA\n")

for log in logs:
    print(log)

cursor.close()
con.close()
