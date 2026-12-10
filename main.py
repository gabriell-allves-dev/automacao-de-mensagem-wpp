from functions import menu, menu_msg, invalido, criado_msg, visualizar_msg, remover_msg
while True:
    opcao = menu()

    if opcao == 1:
        while True:
            opcao = menu_msg()
            
            if opcao == 1:
                criado_msg()
            
            elif opcao == 2:
                visualizar_msg()

            elif opcao == 3:
                remover_msg()

            elif opcao == 4:
                break

    elif opcao ==2:
        print('Em produção')

    elif opcao ==3:
        print('Em produção')

    elif opcao ==4:
        print('Em produção')

    else:
        invalido()