import sqlite3
import hashlib
import getpass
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
        hash_cadastrado = resultado[0]
        salt_cadastrado = resultado[1]    
        salt_bytes = bytes.fromhex(salt_cadastrado)
        print("Usuario encontrado!")

        tentativas = 0
        limite_tentativas = 3
        
        while True:

            senha = getpass.getpass("Digite sua senha: ", echo_char="*")
                       
            
            senha_bytes = senha.encode()
            
            hash_digitado = hashlib.pbkdf2_hmac("sha256", senha_bytes, salt_bytes, 600000)
            
            
            hash_hex = hash_digitado.hex()

            if hash_hex == hash_cadastrado:
                print("Login efetuado com sucesso!")
                break
            else:
  
                tentativas += 1
                tentativas_restantes = limite_tentativas - tentativas
                                
                if tentativas == limite_tentativas:
                    print("Acesso bloqueado!")
                    break
                else:
                    print("Senha incorreta! Digite a senha novamente.")
                    print(f"Restam {tentativas_restantes} tentativas.")                              
                   
    conexao.close()