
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
          
                
            