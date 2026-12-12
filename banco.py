import sqlite3
import secrets
import getpass
from pathlib import Path
from seguranca import gerar_hash, validar_senha, validar_login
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

    while True:

        login = input("Digite seu login para cadastro: ")
        if validar_login(login):
            break
        else:
            print("O nome de usuário não pode estar vazio!")

    
    while True:
        
        senha = getpass.getpass("Digite sua senha: ", echo_char="*")
        if validar_senha(senha):
            break
        else:
            print("A senha deve possuir pelo menos 8 caracteres!")

    hash_hex = gerar_hash(senha, salt)
    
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

        
        tentativas = 0
        limite_tentativas = 3


        while True:
            senha = getpass.getpass("Digite sua senha antiga: ", echo_char="*")

            hash_hex = gerar_hash(senha, salt_cadastrado)
            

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
            if not validar_senha(nova_senha):
                print("A senha deve ter pelo menos 8 caracteres!")
                continue

            confirmar_senha = getpass.getpass("Digite novamente sua senha: ", echo_char="*")

            if nova_senha == senha:
                print("A nova senha deve ser diferente da senha atual!")
                continue
            
            elif nova_senha == confirmar_senha:
                print("Senhas coincidem!")

                novo_salt = secrets.token_hex(16)
                nova_hash_hex = gerar_hash(nova_senha, novo_salt)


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