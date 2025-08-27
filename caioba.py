import sqlite3

banco = sqlite3.connect("cinema.db")


cursor = banco.cursor()

cursor.execute("SELECT titulo, genero FROM filmes") 
cursor.execute("SELECT * FROM filmes WHERE titulo = 'Matrix'")
cursor.execute("SELECT titulo, avaliacao FROM filmes WHERE ano > '2010'")

print(cursor.fetchall())
