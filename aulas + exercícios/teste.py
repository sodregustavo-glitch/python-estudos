#módulos e pacotes

def moedas_metade(p, form=True):
    if form == True:
        print(f'A metade do valor apresentado é: {p / 2:.2f}.')
    else:
        print(f'A metade do valor apresentado é: R${p / 2:.2f}.')


def modeas_dobro(p, form=True):
    if form == True:
        print(f'O dobro do valor apresentado é: {p * 2:.2f}.')
    else:
        print(f'O dobro do valor apresentado é: R${p * 2:.2f}.')


def moedas_aumento(p, a, form=True):
    if form == True:
        print(f'O valor apresentado com um aumento de {a}% é: {p + (p * a / 100):.2f}.')
    else:
        print(f'O valor apresentado com um aumento de {a}% é: R${p + (p * a / 100):.2f}.')


def moedas_reducao(p, r, form=True):
    if form == True:
        print(f'O valor apresentado com uma redução de {r}% é: {p - (p * r / 100):.2f}.')
    else:
        print(f'O valor apresentado com uma redução de {r}% é: R${p - (p * r / 100):.2f}.')


def moedas_resumo(p, a, r):
    print('=' * 40)
    print(f'{'Resumo do Valor':^40}')
    print('=' * 40)
    print(f'{'Preço Analisado:':<20}{'R$':>10}{p:<10.2f}')
    print(f'{'Dobro do Preço:':<20}{'R$':>10}{p * 2:<10.2f}')
    print(f'{'Metade do Preço:':<20}{'R$':>10}{p / 2:<10.2f}')
    print(f'{f'Aumento de {a}%:':<20}{'R$':>10}{p + (p * a / 100):<10.2f}')
    print(f'{f'Redução de {r}%:':<20}{'R$':>10}{p - (p * r / 100):<10.2f}')
    print('=' * 40)


def validacao_de_numero(type, prompt, msg_invalid, msg_valid, min=None, max=None):
    while True:
        try:
            n = type(input(prompt))
            if (min is not None and n < min) or (max is not None and n > max):
                print(msg_invalid)
            else:
                print(msg_valid)
                return n
        except (ValueError, TypeError):
            print('Operação Inválida.')
        except KeyboardInterrupt:
            print('O usuário não informou número.')
            