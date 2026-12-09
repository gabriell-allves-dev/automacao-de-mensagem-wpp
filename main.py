from functions import menu, menu_msg, invalido

opcao = menu()

if opcao == 1:
    opcao = menu_msg()

elif opcao ==2:
    print('Em produção')

elif opcao ==3:
    print('Em produção')

elif opcao ==4:
    print('Em produção')

else:
    invalido()