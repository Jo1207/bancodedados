import sqlite3

#CRIAMOS A CONEXAO COM O BANCO E GUARDAMOS NA VARIAVEL 'BANCO'
banco = sqlite3.connect('banco.db') 

#CRIAMOS A VARIAVEL CURSOR E COLOCAMOS EM UMA VARIAVEL
cursor = banco.cursor()



# #CRIANDO A TABELA PESSOAS COM OS CAMPOS NECESSARIOS
# cursor.execute("CREATE TABLE farmacia(nome text,idade integer,produto text,validade integer,horario integer)")





#  INSERINDO NA TABELA DESEJADA DE VALORES
cursor.execute("INSERT INTO farmacia VALUES ('Gondim',17,'Paracetamol','15/05/27',12)")






#  ENVIANDO OS DADOS
banco.commit()





#  PRINTAR A INFORMAÇÃO
cursor.execute("SELECT * FROM pessoas")
print(cursor.fetchall())





