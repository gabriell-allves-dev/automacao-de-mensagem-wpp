from functions import menu, menu_msg, invalido, criado_msg, visualizar_msg

opcao = menu()

if opcao == 1:
    opcao = menu_msg()
    
    if opcao == 1:
        criado_msg()
    
    elif opcao == 2:
        visualizar_msg()

elif opcao ==2:
    print('Em produção')

elif opcao ==3:
    print('Em produção')

elif opcao ==4:
    print('Em produção')

else:
    invalido()