
from banco import criar_tabela, cadastrar_usuario 
from consulta import validar_login




menu_acesso = {
    1: "Fazer Login",
    2: "Cadastrar novo usuário",
    3: "Alterar senha",
    4: "Sair do sistema"
}

criar_tabela()


while True:

    for numero, menu in menu_acesso.items():
        print(f"[{numero}] {menu}")
    acesso_menu = int(input("Digite seu menu: "))

    if acesso_menu not in menu_acesso:
        print("Opção inválida!")
            
        
    elif acesso_menu == 1:
        print("Você escolheu fazer login!")
        validar_login()
        # while True:
        #     login = input("Digite seu login: ")

        #     if login not in usuarios:
        #         print("Login Inválido! Digite Novamente.")
        #         continue
        #     else:
        #         break


        # tentativas = 0
        # limite_tentativas = 3
        # tentativas_restantes = 0


        # while True:
        #     senha = input("Digite sua senha: ")
            

        #     if senha != usuarios[login]:
                
        #         tentativas += 1
        #         tentativas_restantes = limite_tentativas - tentativas
                
        #         if tentativas == limite_tentativas:
        #             print("Acesso bloqueado!")
        #             break
        #         else:
        #             print("Senha incorreta! Digite a senha novamente.")
        #             print(f"Restam {tentativas_restantes} tentativas.")

        #     else:
        #         print("Login efetuado com sucesso!")
        #         break    

    

    elif acesso_menu == 2:
        cadastrar_usuario()
        # while True:
        #     novo_login = input("Digite seu login: ")
        
        
        #     if novo_login in usuarios:
        #         print("Esse login já existe!")
        #         continue
        #     else:
        #         print("Login liberado")
          
        
        #     nova_senha = input("Digita sua senha: ")
        #     usuarios[novo_login] = nova_senha
        #     print("Senha cadastrada com sucesso!")
        #     break

    elif acesso_menu == 3:
         pass

    elif acesso_menu == 4:
            print("Operação encerrada!")
            break
          
                
            