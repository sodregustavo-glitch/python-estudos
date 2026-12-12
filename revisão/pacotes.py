def validacao_de_número(type, prompt, msg_valid=None, msg_invalid=None, min=None, max=None):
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


def validacao_string(prompt, msg_valida=None, msg_invalida=None, validador=None):
    while True:
        a = input(prompt).strip()
        if validador is None:
            if a:
                print(msg_valida)
                return a
        elif validador(a):
            print(msg_valida)
            return a
        print(msg_invalida)


def validacao_nome(prompt, msg_valida=None, msg_invalida=None, validador=None):
    while True:
        a = input(prompt).strip().title()
        if validador is None:
            if a:
                print(msg_valida)
                return a
        elif validador(a):
            print(msg_valida)
            return a
        print(msg_invalida)

'''# Uso simples
nome = validacao_string('Digite seu nome: ')

# Uso com critério customizado
nome = validacao_string(
    'Digite seu nome: ',
    msg_invalida='Nome deve conter pelo menos 2 letras.',
    validador=lambda x: len(x) >= 2 and any(c.isalpha() for c in x)
)'''


def adicionar_aluno():
    nome = validacao_nome('Digite seu nome completo: ', 'Nome Cadastrado.','Nome não deve conter números, caracteres especiais ou ser vazio.', validador=lambda x: len(x) > 0 and not any(c.isdigit() for c in x))
    idade = validacao_de_número(int, 'Digite sua idade: ', 'Idade Cadastrada.', 'Idade fora do escopo do programa.', 10, 50)
    curso = validacao_nome('Digite seu curso: ', 'Curso Cadastrado.','Nome do curso deve conter ao menos uma letra.', validador=lambda x: len(x) > 0 and any(c.isalpha() for c in x))
    return nome, idade, curso


def consultar_cadastros(dic):
    print(f'{'Nº:':<5}{'Nome:':<30}{'Idade:':>10}{'Curso:':>15}')
    for i, (k, v) in enumerate(dic.items()):
        print(f'{i + 1:<5}{k:<34}{v[0]:<15}{v[1]:<25}')


def remover_aluno(dic):
    print(f'{'Nº:':<5}{'Nome:':<30}{'Idade:':>10}{'Curso:':>15}')
    for i, (k, v) in enumerate(dic.items()):
        print(f'{i + 1:<5}{k:<34}{v[0]:<15}{v[1]:<25}')
    print()
    n = validacao_de_número(int, 'Qual cadastro deseja remover (digite a opção): ', '', 'Opção Inválida', 0, len(dic) + 1)
    print()
    for i, k in enumerate(dic.keys()):
        if i == n - 1:
            chave = k
    if chave:
        dic.pop(chave)
        print('Cadastro Removido com Sucesso!')


def consultar_aluno(dic):
    n = validacao_nome('Digite o nome para consulta: ', '','Nome não deve conter números, caracteres especiais ou ser vazio.', validador=lambda x: len(x) > 0 and not any(c.isdigit() for c in x))
    print()
    contador = 1
    encontrou = False
    for k, v in dic.items():
        print(f'{'Nº:':<5}{'Nome:':<30}{'Idade:':>10}{'Curso:':>15}')
        if n.lower() in k.lower():
            print(f'{contador:<5}{k:<34}{v[0]:<15}{v[1]:<25}')
            contador += 1
            encontrou = True
    
    if not encontrou:
        print('Nenhum aluno encontrado com esse nome.')


def calcular_IR(n):
    if n <= 2259.20:
        print('Seu salário ocupa a faixa de valor isenta de IR.')
    elif 2259.20 < n <= 2826.65:
        print('Seu salário ocupa a faixa de valor com IR de 7,5%.')
        print(f'Seu IR será de: R${n * 0.075:.2f}')
        print(f'Seu salário líquido será de: R${n - (n * 0.075):.2f}')
    elif 2826.65 < n <= 3751.05:
        print('Seu salário ocupa a faixa de valor com IR de 15%.')
        print(f'Seu IR será de: R${n * 0.15:.2f}')
        print(f'Seu salário líquido será de: R${n - (n * 0.15):.2f}')
    elif 3751.05 < n <= 4664.68:
        print('Seu salário ocupa a faixa de valor com IR de 22,5%.')
        print(f'Seu IR será de: R${n * 0.225:.2f}')
        print(f'Seu salário líquido será de: R${n - (n * 0.225):.2f}')
    else:
        print('Seu salário ocupa a faixa de valor com IR de 27,5%.')
        print(f'Seu IR será de: R${n * 0.275:.2f}')
        print(f'Seu salário líquido será de: R${n - (n * 0.275):.2f}')


import cmath

def resolver_equacao_2grau(a, b, c):
    if a == 0:
        return 'Não é uma equação do segundo grau, pois a = 0.'
    
    delta = b**2 - 4*a*c
    
    x1 = (-b + cmath.sqrt(delta)) / (2*a)
    x2 = (-b - cmath.sqrt(delta)) / (2*a)
    
    if delta > 0:
        return f'Delta = {delta}. Duas raízes reais distintas: x1 = {x1.real}, x2 = {x2.real}'
    elif delta == 0:
        return f'Delta = {delta}. Uma raiz real dupla: x = {x1.real}'
    else:
        return f'Delta = {delta}. Raízes complexas: x1 = {x1}, x2 = {x2}'
    

import cmath

def resolver_equacao_2grau_parabolas(a, b, c):
    if a == 0:
        return 'Não é uma equação do segundo grau, pois a = 0.'
    
    delta = b**2 - 4*a*c
    
    x1 = (-b + cmath.sqrt(delta)) / (2*a)
    x2 = (-b - cmath.sqrt(delta)) / (2*a)
    
    if delta > 0:
        if a > 0:
            return f'Delta = {delta}. Duas raízes reais distintas: x1 = {x1.real}, x2 = {x2.real}. \nA parábola intercepta o eixo x em dois pontos e é voltada para cima.'
        else:
            return f'Delta = {delta}. Duas raízes reais distintas: x1 = {x1.real}, x2 = {x2.real}. \nA parábola intercepta o eixo x em dois pontos e é voltada para baixo.'
    elif delta == 0:
        if a > 0:
            return f'Delta = {delta}. Uma raiz real dupla: x = {x1.real}. \nA parábola tangencia o eixo x em um ponto e é voltada para cima.'
        else:
            return f'Delta = {delta}. Uma raiz real dupla: x = {x1.real}. \nA parábola tangencia o eixo x em um ponto e é voltada para baixo.'
    else:
        if a > 0:
            return f'Delta = {delta}. Raízes complexas: x1 = {x1}, x2 = {x2}. \nA parábola não intercepta o eixo x e é voltada para cima.'
        else:
            return f'Delta = {delta}. Raízes complexas: x1 = {x1}, x2 = {x2}. \nA parábola não intercepta o eixo x e é voltada para cima.'
        

def autenticacao_login_senha(login, senha):
    x = 'admin'
    y = '1234'

    if login == x and senha == y:
        return 'Acesso Permitido!'
    elif login == x and senha != y or login != x and senha == y:
        return 'Usuário ou senha incorretos. Tente Novamente.'
    else:
        return 'Usuário não encontrado!'
    

def soma_par_loop_for(x, y):
    soma = 0
    for a in range(x, y + 1):
        if a % 2 == 0:
            soma += a
    return f'A soma dos números pares entre {x} e {y} é: {soma}'


def exibir_tabuada(z):
    for  x in range(1, 11):
        print(f'{z} x {x} = {z * x}')


def fatorial(n):
    f = 1
    a = []
    if n == 0:
        return f'{n}! é igual a 1.'
    else:
        for c in range(1, n + 1):
            f *= c
            a.append(c)
        a.reverse()
        r = f'{n}! é: {' x '.join(map(str, a))} = {f}'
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
        

def numero_primo(n):
    t = 0
    for c in range(1, n + 1):
        if n % c == 0:
            print(f'\033[33m', end=' ')
            t += 1
        else:
            print(f'\033[31m', end=' ')
        print(f'{c}', end=' ')
    print(f'\n\033[mO número {n} foi divisível {t} vezes.')
    if t == 2:
        return f'E por isso o número {n} é primo.'
    else:
        return f'E por isso o número {n} não é primo.'
    

def piramide(n):
    for i in range(n):
        for j in range(i, n):
            print(' ', end='')
        for j in range(i + 1):
            print('*', end='')
        for j in range(i):
            print('*', end='')
        print()


def jogo_adivinhacao(m, n):
    r = ''
    if m == n:
        print('Você Acertou!!!')
        r = 'S'
        return r
    elif m < n:
        print('Você Errou!!! É mais!')
        r = 'N'
        return r
    else:
        print('Você Errou!!! É menos!')
        r = 'N'
        return r
    

def número_par(n):
    if n % 2 == 0:
        return True
    else:
        return False
    

def calcula_media(lista):
    if not lista:
        return f'A lista está vazia.'
    else:
        media = sum(lista) / len(lista)
        return f'A média dos valores da lista é: {media:.1f}'
    

def encontra_max_min(lista):
    maior = menor = 0
    for i, v in enumerate(lista):
        if i == 0:
            maior = menor = v
        else:
            if v > maior:
                maior = v
            elif v < menor:
                menor = v
    return (maior, menor)


def conta_vogais(texto):
    quant_total = 0
    vogais = []
    for x in texto.upper():
        if x in 'AEIOUÁÉÍÓÚÀÈÌÒÙÂÊÎÔÛÃÕÄËÏÖÜ':
            quant_total += 1
            if x not in vogais:
                vogais.append(x)
    return (quant_total, vogais)


def inverte_string(s):
    a = ''
    for x in range(len(s) - 1, -1, -1):
        a += s[x]
    return a


def agrupa_por_paridade1(lista):
    paridade = {'Pares': [],
                'Ímpares': []}
    for x in lista:
        if x % 2 == 0:
            paridade['Par'].append(x)
        else:
                paridade['Ímpar'].append(x)
    return paridade


def agrupa_por_paridade(lista):

    return {
        'Pares': [x for x in lista if x % 2 == 0],
        'Ímpares': [x for x in lista if x % 2 != 0]
    }


def calcula_imc(peso, altura):
    imc = peso / altura ** 2
    valor_imc = float(f'{imc:.1f}')
    if imc < 18.5:
        classificacao = 'Baixo Peso'
    elif 18.5 <= imc < 24.9:
        classificacao = 'Peso Normal'
    elif 25 <= imc < 29.9:
        classificacao = 'Sobrepeso'
    elif 30 <= imc < 34.9:
        classificacao = 'Obesidade I'
    elif 35 <= imc < 39.9:
        classificacao = 'Obesidade II'
    else:
        classificacao = 'Obesidade III'
    return f'O seu IMC e sua classificação são, respectivamente: {(valor_imc, classificacao)}'


def merge_ordenado(lista1, lista2):
    lista3 = lista1 + lista2
    lista4 = []
    while lista3:
        menor = min(lista3)
        lista4.append(menor)
        lista3.remove(menor)
    return lista4


def processa_notas(dic_notas):
    alunos_media = {}
    for k, v in dic_notas.items():
        media = sum(v) / len(v)
        alunos_media[k] = media
    return alunos_media


def valida_senha(senha):
    if len(senha) < 8:
        print('Senha com menos de 8 caracteres.')
    
    if not any(c.isupper() for c in senha):
        print('Senha não tem pelo menos uma letra maiúscula.')
    
    if not any(c.islower() for c in senha):
        print('Senha não tem pelo menos uma letra minúscula.')

    if not any(c.isdigit() for c in senha):
        print('Senha não tem pelo menos um dígito númerico.')

    if len(senha) >= 8 and any(c.isupper() for c in senha) and any(c.islower() for c in senha) and any(c.isdigit() for c in senha):
        return f'Senha Cadastrada com Sucesso!'
    

def valida_senha2(senha):
    if len(senha) < 8:
        return False, 'Senha com menos de 8 caracteres.'

    if not any(c.isupper() for c in senha):
        return False, 'Senha não possui letra maiúscula.'

    if not any(c.islower() for c in senha):
        return False, 'Senha não possui letra minúscula.'

    if not any(c.isdigit() for c in senha):
        return False, 'Senha não possui dígito numérico.'
    
    return True


def remove_duplicados(lista):
    lista1 = []
    for v in lista:
        if v not in lista1:
            lista1.append(v)
    return lista1


def matriz_identidade(n):
    if n <= 0:
        return 'n deve ser maior que 0.'
    
    matriz = []
    for i in range(n):
        linha = []
        for j in range(n):
            if i == j:
                linha.append(1)
            else:
                linha.append(0)
        matriz.append(linha)
    return matriz


def matriz_identidade1(n):
    if n <= 0:
        return 'n deve ser maior que 0.'
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


#########################################
def cadastrar_cliente(dic):
    nome = validacao_nome1('Digite seu nome completo: ', 'Nome Cadastrado.', 'Nome Inválido. Tente Novamente!', validador=nome_valido)
    if nome in dic:
        print('Cliente já cadastrado.')
        return
    print('''Como deseja começar seu saldo?
[1] Saldo inicial R$0.00.
[2] Fazer uma transferência.''')
    opção = validacao_de_número1(int, '\nDigite a opção desejada: ', None, 'Opção Inválida. Tente Novamente.', 1, 2)
    if opção == 1:
        saldo = 0
    else:
        saldo = validacao_de_número1(float, 'Quanto você deseja transferir: R$', 'Valor Cadastrado.', 'Valor Inválido. Tente Novamente.', 1)
    dic[nome] = saldo
    print('Cliente cadastrado com sucesso.')


def depositar(dic):
    nome = validacao_nome1('Digite seu nome completo para começar o depósito: ', None, 'Nome inválido. Tente Novamente!', validador=nome_valido)
    if nome not in dic:
        print('Cliente não encontrado.')
        return
    print(f'Saldo atual: R${dic[nome]:.2f}')
    valor = validacao_de_número1(float, 'Quanto deseja depositar? R$', 'Valor cadastrado.', 'Valor inválido.', 1)
    dic[nome] += valor
    print(f'Depósito realizado na conta de {nome}.')
    print(f'Saldo atual: R${dic[nome]:.2f}')
    


def sacar(dic):
    LIMITE = 3000
    nome = validacao_nome1('Digite seu nome completo para começar o saque: ', None, 'Nome Inválido. Tente Novamente!', validador=nome_valido)
    if nome not in dic:
        print('Cliente não encontrado.')
        return
    print(f'Saldo atual: R${dic[nome]:.2f}')
    valor = validacao_de_número1(float, 'Quanto deseja sacar? R$', None, None, 1)
    if valor <= LIMITE:
        if dic[nome] - valor >= 0:
            print('Saque Permitido.')
            dic[nome] -= valor
            print(f'Saque realizado na conta de {nome}.')
            print(f'Saldo atual: R${dic[nome]:.2f}')
        else:
            print('Saque Inválido. Saldo na conta ficará negativo.')
    else:
        print('Valor excede o limite de R$3000.00 por saque.')



def consultar_saldo(dic):
    nome = validacao_nome1('Digite seu nome completo: ', None, 'Nome inválido.', validador=nome_valido)
    if nome not in dic:
        print('Cliente não encontrado.')
        return
    print(f'{nome}: R${dic[nome]:.2f}')


def listar_clientes(dic):
    print('\nCLIENTES CADASTRADOS:\n')
    for i, (k, v) in enumerate(dic.items(), start=1):
        print(f'{i:02d}. {k:<30}: R${v:>10.2f}')



def validacao_nome1(prompt, msg_valida=None, msg_invalida=None, validador=None):
    while True:
        a = ' '.join(input(prompt).split()).title()
        if validador is None:
            if a:
                if msg_valida is not None:
                    print(msg_valida)
                return a
        elif validador(a):
            if msg_valida is not None:
                print(msg_valida)
            return a
        if msg_invalida is not None:
            print(msg_invalida)


def validacao_de_número1(type, prompt, msg_valid=None, msg_invalid=None, min=None, max=None):
    while True:
        try:
            n = type(input(prompt))
            if (min is not None and n < min) or (max is not None and n > max):
                if msg_invalid is not None:
                    print(msg_invalid)
            else:
                if msg_valid is not None:
                    print(msg_valid)
                return n
        except (ValueError, TypeError):
            print('Operação Inválida.')
        except KeyboardInterrupt:
            print('Operação cancelada pelo usuário.')
            return None


def existe_cliente(dic):
    if not dic:
        print('Cadastro vazio.')
        return False
    return True


def nome_valido(nome):
    return len(nome) > 0 and not any(c.isdigit() for c in nome)