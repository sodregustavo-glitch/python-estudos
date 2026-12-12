def fatorial(n):
    f = 1
    a = []
    for c in range(1, n + 1):
        f *= c
        a.append(c)
    a.reverse()
    r = f'{' x '.join(map(str, a))} = {f}'
    return r


def fibonacci(n):
    if n != 0:
        termos = [1, 1]
        ultimo = 1
        penultimo = 1
        if n == 1:
            return f'O primeiro termo da sequência de Fibonacci é: {termos[0]}.'
        elif n == 2:
            return f'A sequência de 2 termos em Fibonacci é: {', '.join(map(str, termos))}.'
        else:
            cont = 3
            while cont <= n:
                termo = ultimo + penultimo
                penultimo = ultimo
                ultimo = termo
                cont += 1
                termos.append(termo)
            return f'A sequência de Fibonacci com {n} termos é: {', '.join(map(str, termos))}.'


def validacao_numero_positivo_input(type, prompt):
    while True:
        try:
            n = type(input(prompt))
            if n <= 0:
                print('Número Inválido. Apenas números maiores que 0.')
            else:
                print('Número Cadastrado.')
                return n
        except ValueError:
            print('Operação Inválida.')


def validacao_de_continuidade(prompt):
    while True:
        r = str(input(prompt)).strip().upper()
        if not r:
            print('Operação Inválida.')
        else:
            if r in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
                return r
            else:
                print('Operação Inválida.')


def menor_maior_e_soma_valor(lst):
    print(f'O menor número dentre os que foram apresentados é: {min(lst)}.')
    print(f'O maior número dentre os que foram apresentados é: {max(lst)}.')
    print(f'A soma dos valores apresentados é de: {sum(lst)}.')


def validacao_idade_input(type, prompt):
    while True:
        try:
            n = type(input(prompt))
            if n <= 0:
                print('Idade Inválida. Apenas idades maiores que 0.')
            else:
                print('Idade Cadastrada.')
                return n
        except ValueError:
            print('Operação Inválida.')


def media(lst):
    media = sum(lst) / len(lst)
    return media


def validacao_de_numero(type, prompt, msg_invalid, msg_valid, min=None, max=None):
    while True:
        try:
            n = type(input(prompt))
            if (min is not None and n < min) or (max is not None and n > max):
                print(msg_invalid)
            else:
                print(msg_valid)
                return n
        except ValueError:
            print('Operação Inválida.')

