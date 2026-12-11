import sqlite3
import hashlib
import secrets
import getpass
from pathlib import Path
caminho_banco = Path(__file__).parent / "usuarios.db"



def criar_tabela():

    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.cursor()


    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY,
            login TEXT NOT NULL UNIQUE,
            senha_hash TEXT NOT NULL,
            salt TEXT
        )
    """)

    conexao.commit()
    conexao.close()


def cadastrar_usuario():

    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.cursor()

    salt = secrets.token_hex(16)

    login = input("Digite seu login para cadastro: ")
    senha = getpass.getpass("Digite sua senha: ", echo_char="*")
    senha_bytes = senha.encode()


    salt_bytes = bytes.fromhex(salt)
    senha_hash = hashlib.pbkdf2_hmac("sha256", senha_bytes, salt_bytes, 600000)

    hash_hex = senha_hash.hex()


    try:
        cursor.execute("""
            INSERT INTO usuarios (login, senha_hash, salt)
            VALUES (?, ?, ?)
        """, (login, hash_hex, salt))
        conexao.commit()
        print("Usuário cadastrado com sucesso!")
    except sqlite3.IntegrityError:
        print("Usuário já existe")
    finally:
        conexao.close()
        
    

