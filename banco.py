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
        
    
def alterar_senha():

    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.cursor()

    login = input("Digite seu login: ")

    cursor.execute("""
            SELECT senha_hash, salt FROM usuarios WHERE login = ?
    """, (login,))

    resultado = cursor.fetchone()

    if resultado is None:
        print("Usuário não encontrado!")
    else:
        print("Usuário encontrado!")
        hash_cadastrado = resultado[0]
        salt_cadastrado = resultado[1]    
        salt_bytes = bytes.fromhex(salt_cadastrado)

        tentativas = 0
        limite_tentativas = 3


        while True:
            senha = getpass.getpass("Digite sua senha antiga: ", echo_char="*")

            senha_bytes = senha.encode()
            hash_digitado = hashlib.pbkdf2_hmac("sha256", senha_bytes, salt_bytes, 600_000)
            hash_hex = hash_digitado.hex()

            if hash_hex == hash_cadastrado:
                print("Senha atual validada com sucesso!")
                break
            
            tentativas += 1
            tentivas_restantes = limite_tentativas - tentativas

            if tentativas == limite_tentativas:
                print("Acesso bloqueado!")
                conexao.close()
                return
            else:
                print("Senha incorreta! Digite a senha novamente.")
                print(f"Restam {tentivas_restantes} tentativas.")
                                
        while True:

            nova_senha = getpass.getpass("Digite sua nova senha: ", echo_char="*")
            confirmar_senha = getpass.getpass("Digite novamente sua senha: ", echo_char="*")

            if nova_senha == senha:
                print("A nova senha deve ser diferente da senha atual!")
                continue
            
            elif nova_senha == confirmar_senha:
                print("Senhas coincidem!")

                novo_salt = secrets.token_hex(16)
                nova_senha_bytes = nova_senha.encode()
                nova_salt_bytes = bytes.fromhex(novo_salt)
                nova_senha_hash = hashlib.pbkdf2_hmac("sha256", nova_senha_bytes, nova_salt_bytes, 600_000)
                nova_hash_hex = nova_senha_hash.hex()

                try:
                    cursor.execute("""
                        UPDATE usuarios
                        SET senha_hash = ?, salt = ?
                        WHERE login = ?
                    """, (nova_hash_hex, novo_salt, login))
                    conexao.commit()
                    print("Senha alterada com sucesso")
                    break
                except sqlite3.Error:
                    conexao.rollback()
                    print("Erro ao alterar a senha!")
                    break

            else:
                print("As senhas não coincidem!")
        
     
    conexao.close()