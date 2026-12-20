import sqlite3
import hashlib

def fazer_login(usuario, senha):
	conexao = sqlite3.connect('banco de dados .db')
	cursor = conexao.cursor()

	# Hash da senha fornecida para comparacao com o hash armazenado
	senha_hash = hashlib.sha256(senha.encode()).hexdigest()
	
	query = "SELECT * FROM usuarios WHERE username = ? AND password_hash = ?"
	cursor.execute(query, (usuario, senha_hash))
	resultado = cursor.fetchone()
	conexao.close()
	return "Acesso Permitido!" if resultado else "Acesso Negado."