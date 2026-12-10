green = '\033[1;32m'
red = '\033[1;31m'
print(f'{green}')
import time

def caixa():
    print('*' * 30)

def invalido():
    print(f'{red}Valor inválido!{green}')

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
            invalido()
            print()

def menu_msg():

    print('[1] - Adicionar mensagem')
    print('[2] - Visualizar mensagem')
    print('[3] - Apagar mensagem cadastrada')
    print('[4] - Executar')
    print('[3] - Voltar')

    try:
        opcao = int(input('Alternativa: '))
        return opcao
    
    except ValueError:
        invalido()
        print()

def criado_msg():
    from pathlib import Path

    msg = input('Mensagem a ser enviada: ')

    arquivo = Path(__file__).parent / 'mensagem.txt'

    with open(arquivo, 'w', encoding='utf-8') as arq:
        arq.write(msg)

    print('Cadastrando mensagem...\n')
    time.sleep(1.5)
    print('MENSAGEM CADASTRADA!\n')
    time.sleep(0.5)
    print('Voltando para o menu...')
    time.sleep(1)

def visualizar_msg():
    from pathlib import Path

    arquivo = Path(__file__).parent / 'mensagem.txt'

    print('Procurando mensagem cadastrada...\n')

    if not arquivo.exists():
        print('Nenhuma mensagem cadastrada...')

    with open(arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()

    if conteudo.strip():
        print(f'Mensagem cadastrada: {conteudo}')

    else:
        print('Nenhuma mensagem cadastrada...')

def remover_msg():
    from pathlib import Path

    arquivo = Path(__file__).parent / 'mensagem.txt'

    with open(arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()

    if conteudo.strip():
        arquivo.write_text('', encoding='utf-8')
        print('Mensagem removida!')

        print('Removendo mensagem...')
        time.sleep(1.5)
        print(f'{red}MENSAGEM CADASTRADA REMOVIDA!{green}')
        time.sleep(1)
        print('Voltando para o menu...')
        time.sleep(0.5)

    else:
        print(f'{red}Nenhuma mensagem cadastrada...{green}')