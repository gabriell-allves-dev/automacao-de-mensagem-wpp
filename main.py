from functions import *
import time

aviso()

while True:
    opcao = menu()

    if opcao == 1:
        while True:
            opcao = menu_msg()
            
            if opcao == 1:
                add_msg()
            
            elif opcao == 2:
                see_msg()

            elif opcao == 3:
                del_msg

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
                see_ctt()

            elif opcao == 3:
                opcao = menu_del_ctt()

                if opcao == 1:
                    del_ctt()

                elif opcao == 2:
                    del_all_ctt()

            elif opcao == 4:
                print()

                caixa()
                print('Voltando para o menu...')
                caixa()
                print()
                time.sleep(1.5)
                break

    elif opcao ==3:
        while True:
            opcao = menu_wpp()

            if opcao == 1:
                open_wpp_web()
                executar()
                break


            elif opcao == 2:
                open_wpp_app()
                executar()
                break

    
    elif opcao ==4:
        break

    else:
        print()
        caixa()
        invalido()
        caixa()
        print()