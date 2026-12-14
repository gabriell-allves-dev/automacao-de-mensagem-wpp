green = '\033[1;32m'
red = '\033[1;31m'
print(f'{green}')
import time

def caixa():
    print('*' * 30)

def invalido():
    print(f'{red}Valor inválido!{green}')

def menu():
    print('=' * 30 )
    print('MENU INICIAL')
    print('=' * 30 )
    print()

    while True:
        caixa()
        print('[1] - Mensagem')
        print('[2] - Contatos')
        print('[3] - Executar')
        print('[4] - Sair')
        caixa()
        print()

        try:
            caixa()
            opcao = int(input('Alternativa: '))
            caixa()
            return opcao
            
        except ValueError:
            caixa()
            print()
            caixa()
            invalido()
            caixa()
            print()

def menu_msg():
    print()
    print('=' * 30 )
    print('MENU MENSAGEM')
    print('=' * 30 )
    print()
    
    caixa()
    print('[1] - Adicionar mensagem')
    print('[2] - Visualizar mensagem')
    print('[3] - Apagar mensagem cadastrada')
    print('[4] - Voltar')
    caixa()
    print()

    try:
        caixa()
        opcao = int(input('Alternativa: '))
        caixa()
        return opcao
    
    except ValueError:
        caixa()
        print()
        caixa()
        invalido()
        caixa()

def add_msg():
    from pathlib import Path

    print()
    caixa()
    msg = input('Mensagem a ser enviada: ')
    caixa()

    arquivo = Path(__file__).parent / 'mensagem.txt'

    with open(arquivo, 'w', encoding='utf-8') as arq:
        arq.write(msg)

    print()
    caixa()
    print('Cadastrando mensagem...')
    caixa()
    print()
    time.sleep(1.5)
    caixa()
    print('MENSAGEM CADASTRADA!')
    caixa()
    print()
    time.sleep(0.5)
    caixa()
    print('Voltando para o menu...')
    caixa()
    time.sleep(1)

def see_msg():
    from pathlib import Path

    arquivo = Path(__file__).parent / 'mensagem.txt'

    print()
    caixa()
    print('Procurando mensagem cadastrada...')
    caixa()

    time.sleep(2)

    if not arquivo.exists():
        print()
        caixa()
        print(f'{red}ARQUIVO NÃO EXISTE!{green}')
        caixa()
        time.sleep(1.5)

    with open(arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()

    if conteudo.strip():
        print()
        caixa()
        print(f'Mensagem cadastrada: {conteudo}')
        caixa()
        time.sleep(3)

        print()
        caixa()
        print('Voltando para o menu...')
        caixa()
        time.sleep(1.5)


    else:
        print()
        caixa()
        print(f'{red}NENHUMA MENSAGEM CADASTRADA!{green}')
        caixa()

def del_msg():
    from pathlib import Path

    arquivo = Path(__file__).parent / 'mensagem.txt'

    with open(arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()

    print()
    time.sleep(1)
    caixa()
    print('Procurando mensagem...')
    caixa()
    time.sleep(1.5)

    if conteudo.strip():
        arquivo.write_text('', encoding='utf-8')

        print()
        caixa()
        print('Removendo mensagem...')
        caixa()
        print()

        time.sleep(1.5)
        caixa()
        print(f'{red}MENSAGEM CADASTRADA REMOVIDA!{green}')
        caixa()
        print()
        time.sleep(1)
        caixa()
        print('Voltando para o menu...')
        caixa()
        time.sleep(0.5)

    else:
        print()
        caixa()
        print(f'{red}NENHUMA MENSAGEM CADASTRADA!{green}')
        caixa()
        print()

def menu_ctt():
    print()
    print('=' * 30 )
    print('MENU CONTATOS')
    print('=' * 30 )
    print()
    

    print()
    caixa()
    print('[1] - Adicionar contatos')
    print('[2] - Visualizar contatos')
    print('[3] - Remover contatos')
    print('[4] - Voltar ao menu inicial')
    caixa()
    print()

    try:
        caixa()
        opcao = int(input('Alternativa: '))
        return opcao

    except ValueError:
        print()
        caixa()
        invalido()
        caixa()

def add_ctt():
    from pathlib import Path

    arquivo = Path(__file__).parent / 'contatos.txt'
    
    with open(arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()

    if not conteudo.strip():
        contatos = []

    else: 
        contatos = conteudo.splitlines()

    print()
    caixa()
    contato = input('Contato: ')
    caixa()
    print()
    time.sleep(1)

    contatos.append(contato)
    contatos.sort(key=str.lower)

    with open(arquivo, 'w', encoding='utf-8') as arq:
        arq.write('\n'.join(contatos))

    caixa()
    print(f'Contato: {contato}\n')
    time.sleep(1)
    print('CADASTRADO COM SUCESSO!')
    caixa()
    time.sleep(0.5)
    print()

    while True:
        caixa()
        print('[1] - Adicionar mais contatos')
        print('[2] - Voltar')
        caixa()
        print()
        
        try:
            caixa()
            opcao = int(input('Alternativa: '))
            caixa()

        except ValueError:
            print()
            caixa()
            invalido()
            caixa()
            print()
            continue

        if opcao == 1:
            print()
            caixa()
            contato = input('Contato: ')
            caixa()
            print()

            contatos.append(contato)
            contatos.sort(key=str.lower)
            time.sleep(1)
            
            caixa()
            print(f'Contato: {contato}\n')
            time.sleep(1)
            print('CADASTRADO COM SUCESSO!')
            caixa()
            time.sleep(0.5)
            print()

            with open(arquivo, 'w', encoding='utf-8') as arq:
                arq.write('\n'.join(contatos))

        elif opcao == 2:
            print()

            caixa()
            for contato in contatos:
                print(f'{contato} cadastrado com sucesso!\n')
            caixa()
            
            print()
            caixa()
            print('Voltando para o menu...')
            caixa()
            time.sleep(2)
            break

def see_ctt():
    from pathlib import Path

    arquivo = Path(__file__).parent / 'contatos.txt'

    with open(arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()

    print()
    caixa()
    print(f'Contatos cadastrados:\n{conteudo}')
    caixa()
    print()
    time.sleep(3)

    print()
    caixa()
    print('Voltando para o menu inicial...')
    caixa()
    print()
    time.sleep(2.5)

def del_ctt():
    from pathlib import Path
    
    arquivo = Path(__file__).parent / 'contatos.txt'

    with open(arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()

    contatos = conteudo.splitlines()
    print()

    caixa()
    print(f'[ Contatos cadastrados ]')
    for nome in contatos:
        print(f'{nome}')
        time.sleep(0.5)
    caixa()
    print()

    removidos = []

    while True:
        caixa()
        nome = input('Nome do contato que deseja remover: ')
        caixa()
        print()
        time.sleep(1.5)

        if nome in contatos:
            removidos.append(nome)
            contatos.remove(nome)
            caixa()
            print(f'{nome} foi removido')
            caixa()

        else:
            caixa()
            print('Contato não cadastrado!')
            caixa()

        print()
        caixa()
        resposta = input('Deseja remover mais nomes?\n[Y/N]: ')
        caixa()
        print()

        if resposta.upper() == 'Y':
            pass

        elif resposta.upper() == 'N':
            with open(arquivo, 'w', encoding='utf-8') as arq:
                arq.write('\n'.join(contatos))

            caixa()
            print(f'Contatos removidos:')

            for nome in removidos:
                print(f'{nome}')
                time.sleep(0.5)
            caixa()
            time.sleep(0.5)
            print()
            caixa()
            print('Voltando para o menu pricipal...')
            caixa()
            time.sleep(1.5)
            break

def del_all_ctt():
    from pathlib import Path
        
    arquivo = Path(__file__).parent / 'contatos.txt'

    with open(arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()

    nomes = conteudo.splitlines()
    contador = 0.0

    print()
    caixa()
    print('[ CONTATOS CADASTRADOS ]\n')

    for nome in nomes:
        time.sleep(0.5)
        print(nome)
        contador += 0.5
        time.sleep(0.5)

    caixa()

    print()
    caixa()
    print('Removendo todos os contatos cadastrados...')
    caixa()
    print()
    time.sleep(contador)

    with open(arquivo, 'w', encoding='utf-8') as arq:
        pass
    

    caixa()
    print(f'{red}TODOS OS CONTATOS FORAM REMOVIDOS!{green}')
    caixa()
    print()
    time.sleep(0.5)

    caixa()
    print('Voltando para o menu...')
    caixa()
    time.sleep(1.5)

def menu_del_ctt():

    print()
    caixa()
    print('[1] - Remover contatos')
    print('[2] - Remover todos os contatos')
    caixa()
    print()
    time.sleep(0.5)

    try:
        caixa()
        opcao = int(input('Alternativa: '))
        caixa()

        if opcao in (1,2):
            return opcao

        else:
            print()
            caixa()
            invalido()
            caixa()
    
    except ValueError:
        print()
        caixa()
        invalido()
        caixa()

def menu_wpp():
    print()
    caixa()
    print('[1] - WhatsApp Web')
    time.sleep(0.3)
    print('[2] - WhatsApp app')
    caixa()
    time.sleep(1)

    print()

    try:
        opcao = int(input('Alternativa: '))

        if opcao in (1,2):
            return opcao

        else:
            print()
            caixa()
            invalido()
            caixa()

    except ValueError:
        print()
        caixa()
        invalido()
        caixa()
        print()

def open_wpp_web():
    import webbrowser

    webbrowser.open('https://web.whatsapp.com')

def open_wpp_app():
    import subprocess

    try:
        subprocess.Popen(
            ['cmd', '/c', 'start', '', 'whatsapp:'],
            shell=False
        )

    except Exception as erro:
        print(f'Erro ao abrir WhatsApp: {erro}')

    finally:
        time.sleep(5)

def aviso():
    caixa()
    print(f'{red}É NECESSÁRIO FAZER O LOGIN NO WHATSAPP\nANTES DE EXECUTAR O CÓDIGO!{green}')
    caixa()
    print()

    caixa()
    print(f'{red}O CÓDIGO DARÁ CONTINUIDADE EM...{green}')
    caixa()

    for c in range(5,0,-1):
        print(f'{red}{c}...{green}')
        time.sleep(1)
        
def executar():
    import pyperclip
    import pyautogui
    from pathlib import Path

    arquivo_ctt = Path(__file__).parent / 'contatos.txt'
    arquivo_msg = Path(__file__).parent / 'mensagem.txt'

    with open(arquivo_msg, 'r', encoding='utf-8') as arq:
        msg = arq.read().strip()
    
    with open(arquivo_ctt, 'r', encoding='utf-8') as arq:
        contato = arq.read().splitlines()

    time.sleep(1.5)

    for nome in contato:
        time.sleep(1)
        pyautogui.click(256,120)
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(0.5)
        pyautogui.press('backspace')
        time.sleep(1)

        pyperclip.copy(nome.strip())
        time.sleep(0.5)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)
        pyperclip.copy(msg)
        time.sleep(0.5)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.5)
        pyautogui.press('enter')
