
from banco import criar_tabela, cadastrar_usuario, alterar_senha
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

    try:
        acesso_menu = int(input("Digite o menu: "))
    except ValueError:
        print("Você precisa digitar um numero!")
        continue

    if acesso_menu not in menu_acesso:
        print("Opção inválida!")
            
        
    elif acesso_menu == 1:
        print("Você escolheu fazer login!")
        validar_login()
                    

    elif acesso_menu == 2:
        cadastrar_usuario()
        

    elif acesso_menu == 3:
         alterar_senha()        

    elif acesso_menu == 4:
            print("Operação encerrada!")
            break
          
                
            