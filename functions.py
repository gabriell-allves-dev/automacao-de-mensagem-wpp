def menu():
    while True:
        print('[1] - Mensagem')
        print('[2] - Contatos')
        print('[3] - Executar')
        print('[4] - Sair')
        
        try:
            opcao = int(input('Alternativa: '))
            return opcao
            
        except ValueError:
            print('Valor inválido!')
            print()

def menu_msg():

    print('[1] - Adicionar mensagem')
    print('[2] - Visualizar mensagem')
    print('[3] - Executar')
    print('[4] - Voltar')

    try:
        opcao = int(input('Alternativa: '))
        return opcao
    
    except ValueError:
        print('Valor inválido!')
        print()