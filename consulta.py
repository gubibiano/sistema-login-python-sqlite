import sqlite3
import hashlib
from pathlib import Path
caminho_banco = Path(__file__).parent / "usuarios.db"



def validar_login():


    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.cursor()


    login = input("Digite seu login: ")
    

    cursor.execute("""
        SELECT senha_hash, salt FROM usuarios
        WHERE login = ?
    """, (login,))

    resultado = cursor.fetchone()
    if resultado is None:
        print("Login Inválido!")
    else:
        senha = input("Digite sua senha: ")
        print("Usuario encontrado!")
        hash_cadastrado = resultado[0]
        salt_cadastrado = resultado[1]
        senha_digitada = senha
        senha_bytes = senha_digitada.encode()
        salt_bytes = bytes.fromhex(salt_cadastrado)
        hash_digitado = hashlib.pbkdf2_hmac("sha256", senha_bytes, salt_bytes, 600000)

        hash_hex = hash_digitado.hex()
        if hash_hex == hash_cadastrado:
            print("Login efetuado com sucesso!")
        else:
            print("Senha incorreta!")



    conexao.close()