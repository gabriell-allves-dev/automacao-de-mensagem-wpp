from functions import menu, menu_msg, invalido, criado_msg, visualizar_msg, remover_msg, caixa, menu_ctt, add_ctt
import time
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
                print()

                caixa()
                print('Voltando para o menu inicial...')
                caixa()
                print()
                time.sleep(1.5)
                break

    elif opcao ==2:
        while True:
            opcao = menu_ctt()

            if opcao == 1:
                add_ctt()

            elif opcao == 2:
                pass

            elif opcao == 3:
                pass

            elif opcao == 4:
                print()

                caixa()
                print('Voltando para o menu inicial...')
                caixa()
                print()
                time.sleep(1.5)
                break

    elif opcao ==3:
        print('Em produção')

    elif opcao ==4:
        print('Em produção')

    else:
        print()
        caixa()
        invalido()
        caixa()
        print()