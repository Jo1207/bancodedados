import sqlite3

banco = sqlite3.connect("loja.db")


cursor = banco.cursor()

cursor.execute("SELECT produto, cliente FROM vendas") 
cursor.execute("SELECT * FROM vendas WHERE Cliente = 'João'")
cursor.execute("SELECT * FROM vendas WHERE Preco_unitario > '50'")

print(cursor.fetchall())