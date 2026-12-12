def validacao_de_numero(type, prompt, msg_invalid=None, msg_valid=None, min=None, max=None):
    #while True:
    try:
        numero = type(input(prompt))
        if (min is not None and numero < min) or (max is not None and numero > max):
            print(msg_invalid)
        else:
            print(msg_valid)
            return numero
    except (ValueError, TypeError):
        print('Operação Inválida.')


def validacao_de_nome(prompt, msg_invalid=None, msg_valid=None):
    nome = str(input(prompt)).strip().title()
    if not nome:
        print(msg_invalid)
    elif any(c.isdigit() for c in nome):
        print(msg_invalid)
    else:
        print(msg_valid)
        return nome


def linha(tam = 42):
    return '-' * tam


def cabeçalho(txt):
    print(linha())
    print(txt.center(42))
    print(linha())


def menu(lista):
    cabeçalho('Menu Principal')
    c = 1
    for item in lista:
        print(f'\033[33m{c}\033[m - \033[34m{item}\033[m')
        c += 1
    print(linha())
    opc = validacao_de_numero(int, '\033[32mSua opção: \033[m', '\033[31mOpção Inválida. Tente Novamente.\033[m', '', 1, len(lista))
    return opc