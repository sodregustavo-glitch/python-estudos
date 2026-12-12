#mundo 1

#tipos primitivos
#int > inteiros, 7, 5, 9
#float > decimais, 4.6, -5.1, 7.0
#bool > true e false
#str > 'olá', '7,5'

#operador da soma/adição +
#operador da subtração -
#operador da multiplicação *
#operador da divisão /
#operador do resto %
#operador da exponenciação **
#operador da divisão inteira //
#operador de igual ==

#ordem de precedência
#1 ()
#2 **
#3 *, /, //, %
#4 +, -

#utilizando módulos
#comando import + biblioteca
#comando from + biblioteca + import + ...
#biblioteca math, funcionalidade ceil, floor, trunc, pow, sqrt, factorial

#manipulando texto
#cadeia de texto é como a frase é para nós, mas estre aspas
#cada caractere é contado, inlcuindo os espaços

#formas de manipular: fatiamento

"""frase = 'kame-hame-ha'
print(frase[5])"""
"""frase = 'kame-hame-ha'
print(frase[5:9])"""
"""frase = 'kame-hame-ha'
print(frase[0:12:2])"""
"""frase = 'kame-hame-ha'
print(frase[:12])"""
"""frase = 'kame-hame-ha'
print(frase[2:])"""
"""frase = 'kame-hame-ha'
print(frase[2::3])"""

#formas de manipular: análise

"""frase = 'kame-hame-ha'
print(len(frase))"""
"""frase = 'kame-hame-ha'
print(frase.count('a'))"""
"""frase = 'kame-hame-ha'
print(frase.count('a', 0))"""
"""frase = 'kame-hame-ha'
print(frase.find('ame'))"""
"""frase = 'kame-hame-ha'
if 'hame' in frase:
    print('sim')"""
"""frase = 'kame-hame-ha'
print('hame' in frase)"""

#fromas de manipular: transformação

"""frase = 'kame-hame-ha'
print(frase.replace('hame', 'kame'))"""
"""frase = 'kame-hame-ha'
print(frase.upper())"""
"""frase = 'Kame-Hame-Ha'
print(frase.lower())"""
"""frase = 'kame-hame-ha'
print(frase.capitalize())"""
"""frase = 'kame-hame-ha'
print(frase.title())"""
"""frase = '  Kame-Hame-Ha  '
print(frase.strip())"""
"""frase = '  Kame-Hame-Ha  '
print(frase.rstrip())"""
"""frase = '  Kame-Hame-Ha  '
print(frase.lstrip())"""

#formas de manipulação: divisão e junção

"""frase = 'kame hame ha'
print(frase.split())"""
'''frase = 'kame hame ha'
print('-'.join(frase))'''

#além disso

"""print('''As referências deste artigo necessitam de formatação.
Por favor, utilize fontes apropriadas contendo título, autor e data para que o verbete permaneça verificável.
(novembro de 2022)''')"""

#condições simples e compostas

#if, else, elif

"""tempo = int(input('Quantos anos tem seu carro? '))
print('carro novo' if tempo <= 3 else 'carro velho')
print('--FIM--')"""

#cores no terminal
#padrão ansi - escape sequence \033[0;33;44m
#style - text - backg
#style - 0(none), 1(bold), 4(underline), 7(negative)
#text - 30(gray), 31(red), 32(green), 33(yellow), 34(blue), 35(purple), 36(cyan), 37(white)
#backg - 40(gray), 41(red), 42(green), 43(yellow), 44(blue), 45(purple), 46(cyan), 47(white)

#prática
#print('\033[7;33;44mOlá Mundo!')
#a = 3
#b = 5
#print(f'O valores de a e b são \033[1;35m{a}\033[m e \033[1;36m{b}\033[m.')

#nome = 'Gustavo'
#print(f'Olá, muito prazer em conhecer, \033[4;35m{nome}\033[4;35m.')

#mundo 2

#condições aninhadas
"""nome = str(input('Qual é o seu nome? '))
if nome == 'Gustavo':
    print('Seu nome é bonito!')
elif nome == 'Pedro' or nome == 'Ana' or nome == 'Maria':
    print('Seu nome é bem popular no Brasil.')
elif nome in 'Paula Cláudia Jéssica':
    print('Belo nome feminino.')
else:
    print('Seu nome é normal.')
print(f'Tenha um bom dia, {nome}!')"""  

#for
#for i in range(1, 10):
#    passo
#pega

#for i in range(0, 3):
#    passo
#    pula
#passo
#pega

#for i in range(0, 3):
#    if moeda:
#        pega
#    passo
#    pula
#passo
#pega
#for c in range(1, 7):
#    print(c)
#print('fim.')

#from time import sleep
#for c in range(10, 0, -1):
#    print(c)
#    sleep(1)
#print('Feliz Ano Novo!!!')

#from time import sleep
#i = int(input('Início: '))
#f = int(input('Fim: '))
#p = int(input('Passo: '))
#for c in range(i, f+1, p):
#    print(c)
#    sleep(0.5)

#for c in range(0, 5):
#    n = int(input('Digite um número: '))
#print('fim')

#s = 0
#for c in range(0, 5):
#    n = int(input('Digite um número: '))
#    s += n
#print(f'o somatório é {s}')

#while

#for c in range (1, 10):
#    print(c, end=' ')

#c = 1
#while c < 10:
#    print(c, end=' ')
#    c += 1

#n = 1
#par = impar = 0
#while n != 0:
#    n = int(input('Digite um número: '))
#    if n != 0:
#        if n % 2 == 0:
#            par += 1
#        else:
#            impar += 1
#print(f'Você digitou {par} números pares e {impar} números ímpares.')

#mundo 3
#tuplas guardam mais de um valor e tornam variáveis simple em compostas.
#existem tuplas, listas e dicionários
# nas tuplas as variáveis são indicadas por índices
# tuplas são IMUTÁVEIS

#lanche = ('hambúrguer', 'suco', 'pizza', 'pudim', 'batata frita')
#print(len(lanche))
#for c in range(0, len(lanche)):
#    print(f'comi {lanche[c]}')

#for c in lanche:
#    print(f'comi {c}')

#for c in range(0, len(lanche)):
#    print(f'comi {lanche[c]} na posição {c}')

#for pos, c in enumerate(lanche):
#    print(f'comi {c} na posição {pos}')

#print(sorted(lanche))

#a = (2, 5, 4)
#b = (5, 8, 1, 2)
#c = a + b
#c = b + a #é diferente de a + b
#print(c)
#print(c.count(5))
#print(set(c))
#print(c.index(8))
#print(c.index(5, 2))

#pessoa = ('Gustavo', 28, 'M', 87)
#del(pessoa)

#tupla = (1, 2, 3, 4, 5)
#lista = list(tupla)
#print(lista, tupla)
#lista.append(6)
#tupla = tuple(lista)
#print(lista, tupla)
#lista.pop()
#tupla = tuple(lista)
#print(lista, tupla)

#a = ('gustavo', 'ferreira', 'sodré')

#(x, z, z) = a
#print(x, z, z)
#(x, *y, z) = a
#print(x, y, z)

#listas
#lanche = ['hambúrguer', 'suco', 'pizza', 'pudim']
#print(lanche)
#print(lanche[3])
#lanche[3] = 'picolé'
#print(lanche)
#lanche.append('pudim')
#print(lanche)
#lanche.insert(0, 'cachorro quente')
#print(lanche)
#del lanche[3]
#lanche.pop(3)
#lanche.remove('picolé')
#print(lanche)

#valores = list(range(4, 11))
#print(valores)
#valores.sort()
#valores.sort(reverse=True)
#valores.reverse()
#print(valores)
#len(valores)

#valores = []
#valores.append(5)
#valores.append(9)
#valores.append(4)
#print(valores)
#for x in range(0, 5):
#    valores.append(int(input('Digite um valor: ')))

#for c, v in enumerate(valores):
#    print(f'Na posição {c} encontrei o valor {v}.')
#print('Cheguei ao fim da lista.')

#a = [2, 3, 4, 5]
#b = a
#print(f'Lista A: {a}')
#print(f'Lista B: {b}')
#b[2] = 6
#print(f'Lista A: {a}')
#print(f'Lista B: {b}')
#a = [2, 3, 4, 5]
#b = a[:]
#b = a.copy()
#b[2] = 6
#print(f'Lista A: {a}')
#print(f'Lista B: {b}')

#dados = list()
#dados.append('Pedro')
#dados.append(25)
#print(dados)
#pessoas = list()
#pessoas.append(dados[:])
#print(pessoas)
#pessoas.append(['Maria', 19])
#pessoas.append(['João', 32])
#print(pessoas)
#print(pessoas[0][0])
#print(pessoas[1][0])
#print(pessoas[2][0])
#print(pessoas[0])
#print(pessoas[1])
#print(pessoas[2])

#teste = list()
#teste.append('Gustavo')
#teste.append(40)
#galera = list()
#galera.append(teste)
#galera.append(teste[:])
#print(teste, galera)
#teste[0] = 'Maria'
#teste[1] = 22
#galera.append(teste)
#galera.append(teste[:])
#print(teste, galera)

#dados = [['João', 19], ['Ana', 33], ['Joaquim', 13], ['Maria', 45]]
#for p in dados:
    #print((p[1]))
    #print(f'{p[0]} tem {p[1]} anos.')

'''galera = []
dados = []
maior = menor = 0
for p in range(0, 6):
    while True:
        nome = str(input('Nome: ')).strip().title()
        if nome == '':
            print('Erro! Tente Novamente.')
        elif any(c.isdigit() for c in nome):
            print('Erro! Tente Novamente.')
        else:
            dados.append(nome)
            print('Nome Cadastrado.')
            break
    while True:
        try:
            idade = int(input('Idade: '))
            if idade < 0 and idade > 120:
                print('Erro! Tente Novamente.')
            else:
                dados.append(idade)
                print('Idade Cadastrada.')
                break
        except ValueError:
            print('Erro! Tente Novamente.')
    galera.append(dados[:])
    dados.clear()
print()
for p in galera:
    if p[1] >= 18:
        print(f'{p[0]} é maior de idade.')
        maior += 1
    else:
        print(f'{p[0]} é menor de idade.')
        menor += 1
print()
print(f'Há {maior} pessoa(s) maior(es) de idade.')
print(f'Há {menor} pessoa(s) menor(es) de idade.')'''


#lista = [True, 'chicago', 2.5, False, 4, 8]
#print(lista[::])
#print(lista[1:])
#print(lista[2:])
#print(lista[:3])
#print(lista[:4])
#print(lista[1:4])
#print(lista[1:6:2])

#palavra = 'terra'
#print(palavra[2:4])

#lista1 = [2.0, 3.5, 4.7]
#lista2 = [1, 5, 9, 11, 15]
#print(sum(lista1),'\n', sum(lista2))
#print(max(lista1),'\n', max(lista2))
#print(min(lista1),'\n', min(lista2))

#nome = 'curso de python 3'
#valor = range(10)
#print(nome, '\n', valor)
#lista1 = list(nome)
#lista2 = list(valor)
#print(lista1, '\n', lista2)

#lista = ['gato', 'chachorro', 'peixe', 'cavalo', 'girafa', 'tubarão']
#print(lista)
#lista[1] = 'papagaio'
#print(lista)
#lista[3:6] = ['leão', 'tigre', 'leopardo']
#print(lista)
#lista[1:2] = ['morcego', 'coruja']
#print(lista)
#lista[1:7] = ['cachorro']
#print(lista)

#lista = ['carro', 'moto', 'caminhão']
#print(lista)
#lista.append('avião')
#print(lista)
#for x in range(len(lista)):
#    print(x, lista[x])

#texto = 'carro, avião'
#lista = list(texto)
#print(lista)
#lista = []
#texto = texto.split(', ')
#lista.append(texto)
#lista.append(texto[0])
#lista.append(texto[1])
#lista.append([texto[0], texto[1]])
#lista.append(texto[:])
#lista.insert(1, 'bicicleta')
#lista.extend(texto)
#print(lista)

#nomes = ['Ana', 'Pedro', 'Marta', 'Clarice', 'beatriz']
#print(nomes)
#nomes.sort()
#print(nomes)
#nomes.append('ana clara')
#nomes.sort()
#print(nomes)
#nomes.sort(key = str.lower)
#print(nomes)

#dicionários
#dados = dict()
#dados = {'nome': 'Pedro', 'idade': 25}
#print(dados['nome'])
#dados['sexo'] = 'M'
#print(dados)
#del dados['idade']
#filmes = {'nome': 'Star Wars', 'ano': 1977, 'diretor': 'George Lucas'}
#print(filmes.values())
#print(filmes.keys())
#print(filmes.items())
#for k, v in filmes.items():
#    print(f'O {k} é {v}.')
#locadora = []
#locadora.append(filmes)
#print(locadora)
#locadora.append({'nome': 'Vingadores', 'ano': 2012, 'diretor': 'Joss Whedon'})
#print(locadora)
#locadora.append({'nome': 'Matrix', 'ano': 1999, 'diretor': 'Wachowski'})
#print(locadora)
#print(locadora[1]['nome'])
#print(locadora[0]['diretor'])
#print(locadora[2]['ano'])

#pessoas = {'nome': 'Gustavo', 'idade': 28, 'sexo': 'M'}
#print(f'O {pessoas['nome']} tem {pessoas['idade']} anos.')
#print(pessoas.items())
#print(pessoas.values())
#print(pessoas.keys())
#pessoas['peso'] = 87.5
#for k, v in pessoas.items():
#    print(f'{k} = {v}')

'''estado = dict()
brasil = list()
for c in range(0, 3):
    estado['uf'] = str(input('Digite o nome do estado: '))
    estado['sigla'] = str(input('Digite a sigla do estado: '))
    brasil.append(estado.copy())
for e in brasil:
    for v in e.values():
        print(v, end=' ')'''

'''notas={'João'   :  9,
       'Maria'  : 10,
       'José': 4}

if notas.get('Peart') == None:
    print("Nao existe aluno Peart")
else:
    print("Aluno existente")'''

'''notas={'João'   :  9,
       'Maria'  : 10,
       'José': 4}

notas.setdefault('Peart', 8)
print(notas)'''

'''notas={'João'   :  9,
       'Maria'  : 10,
       'José'   : 4  }

print(notas)
notas['Marya'] = notas.pop('Maria')
print(notas)'''

'''notas={'João'   :  9,
       'Maria'  : 10,
       'José'   : 4  }

print(notas)

notas['Marya'] = notas['Maria']
del notas['Maria']

print(notas)'''

#a = {'a': 1, 'b': 2}
#a.popitem()
#a.pop()
#a.update({})
#a[]
#tupla = ('item1', 'item2', 'item3')
#tupla2 = ('item1', 'item2', 'item3')
#x, y, z = 0, 1, 2
#dicio = dict.fromkeys(tupla, tupla2)
#print(dicio)
#dicio = {}
#dicio1 = {'nome': 'Ana', 'idade': 28}
#dicio2 = {'nome': 'Pedro', 'idade': 31, 'dicio3': {'nome': 'Júlia', 'idade': 6}}
#dicio['dicio1'] = dicio1.copy()
#dicio['dicio2'] = dicio2.copy()
#print(dicio)

#sets - conjuntos
#conjunto = {1, 2.5, 3.4, 1, 2.5, 3.4}
#conjunto = {'a', 'b', 'c'}
#print(conjunto)
#print(len(conjunto))
#lista = [1, 2, 3, 4, 'a', 'b', 'c', 'd', 1, 2, 3, 4, 'a', 'b', 'c', 'd']
#from random import randint
#lista = [randint(0, 9), randint(0, 9), randint(0, 9), randint(0, 9), randint(0, 9), randint(0, 9)]
#print(lista)
#print(len(lista))
#conjunto = set(lista.copy())
#print(conjunto)
#print(len(conjunto))
#conjunto2 = set(conjunto.copy())
#conjunto2.add(5)
#conjunto2.add('e')
#conjuntos2.pop()
#conjuntos2.remove()
#conjuntos2.discard()
#print(conjunto2)
#conj = list(conjunto2.copy())
#for x in conj:
#    print(x)
#print('e' in conjunto2)

#c1 = {1, 3, 5, 7, 9, 4, 6}
#c2 = {2, 4, 6, 8, 5, 7}
#c3 = c1.union(c2)
#c3 = c1.intersection(c2)
#c1.intersection_update(c2)
#c3 = c1.difference(c2)
#c3 = c2.difference(c1)
#c1.difference_update(c2)
#c2.difference_update(c1)
#c3 = c1.symmetric_difference(c2)
#c1.symmetric_difference_update(c2)
#c2.symmetric_difference_update(c1)
#print(c3)

'''agenda = {'a': {'tel1': '2345', 'tel2': '32456'},
          'b': {'tel1': '9876', 'tel2': '7679'}}

for k, v in agenda.items():
    print(f'{k}: {v['tel1']} e {v['tel2']}')'''

#funções
#def mostralhinha():
#    print('-' * 60)
#mostralhinha()
#def mensagem(msg):
#    print('-' * 30)
#    print(f'{msg:^30}')
#    print('-' * 30)
#mensagem('Gustavo')
#def soma(a, b):
#    s = a + b
#    print(s)
'''a = 4
b = 5
s = a + b
print(s)'''
#soma(4, 5)
'''a = 8
b = 9
s = a + b
print(s)'''
#soma(8, 9)
'''a = 2
b = 1
s = a + b
print(s)'''
#soma(2, 1)
#def contador(* num):
#    print(sum(num))
#contador(2, 1, 7)
#contador(8, 0)
#contador(4, 4, 7, 6, 2)
'''def dobro(l):
    for i, v in enumerate(l):
        l[i] *= 2
    print(l)

valores = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
dobro(valores)'''

#iteractive help
#import datetime
#help(datetime)
#help(len)
#print(input.__doc__)

#docstring
"""def contador(i, f, p):
    '''#docstring
    -> Faz uma contagem e mostra na tela.
    :param i: início da contagem
    :param f: fim da contagem
    :param p: passo da contagem
    :return: sem retorno

    '''
    for x in range(i, f + 1, p):
        print(x, end=' ', flush=True)
    print('FIM!!!')

#contador(2, 10, 2)
help(contador)"""

#parâmetros opcionais
"""def somar(a=0, b=0, c=0):
    '''
    -> Faz a soma de 3 parâmetros e mostra na tela.
    :param a: primeiro valor
    :param b: segundo valor
    :param c: terceiro valor
    Função criada por Gustavo Ferreira Sodré!    
    '''
    s = a + b + c
    print(f'A soma dos valores é igual a {s}.')
    
somar(b=2, c=3)
somar(c=6, a=5)
somar(a=9)"""

"""def somar(*num):
    '''
    -> Faz a soma de quantos parâmetros necessários e mostra na tela.
    :*num: desempacota os parâmetros numéricos atribuídos.
    Função criada por Gustavo Ferreira Sodré!    
    '''
    print(f'A soma dos valores é igual a {sum(num)}.')
somar(3, 2, 5)
somar(8, 4)
somar()"""

#escopo de variáveis
"""def teste():
    x = 8 #escopo local
    print(f'Na função teste, n vale {n}.')
    print(f'Na função teste, x vale {x}.')

# Programa Principal
n = 2 # escopo global
print(f'No programa principal, n vale {n}.')
#print(f'No programa principal, x vale {x}.') #x não faz parte do escopo global
teste()"""

"""def teste(b):
    global a #transforma esse a em global
    a = 8
    b += 4
    c = 2
    print(f'O valor de a na função vale {a}.')
    print(f'O valor de b na função vale {b}.')
    print(f'O valor de c na função vale {c}.')

a = 5
teste(a)
print(f'O valor de a fora da função vale {a}.')"""

#retorno de valores
#return
"""def somar(*num):
    return sum(num)
r1 = somar(3, 7, 5, 8)
r2 = somar(1, 4, 6)
r3 = somar(9, 7)
print(f'Os valores de r1, r2 e r3 são: {r1}, {r2} e {r3}.')
print(f'A soma dos três valores vale {r1 + r2 + r3}.')"""

"""def fatorial(num = 1):
    f = 1
    for c in range(num, 0, -1):
        f *= c
    return f
    
n = 5
print(fatorial(n))"""

"""def LeiaInt(msg):
    ok = False
    valor = 0
    while True:
        n = str(input(msg))
        if n.isnumeric():
            valor = int(n)
            ok = True
        else:
            print('\033[0;31mErro! Digite um número inteiro válido.\033[m')
        if ok:
            break
    return valor"""

#paradigma imperativo
#variáveis, atribuições e sequências

#pedra papel tesoura com função
'''from random import choice
jogador_vitorias = 0
maquina_vitorias = 0

def opção_jogador():
    esc_jog = str(input('Escolha pedra, papel ou tesoura:\n')).strip().upper()
    if esc_jog == 'PEDRA':
        return esc_jog
    elif esc_jog == 'PAPEL':
        return esc_jog
    elif esc_jog == 'TESOURA':
        return esc_jog
    else:
        print('Opção Inválida.')
        opção_jogador()

def opção_maquina():
    esc_maq = choice(['PEDRA', 'PAPEL', 'TESOURA'])
    return esc_maq

while True:
    print('=' * 30)
    esc_jog = opção_jogador()
    esc_maq = opção_maquina()
    print('=' * 30)

    if esc_jog == 'PEDRA' and esc_maq == 'TESOURA' \
        or esc_jog == 'PAPEL' and esc_maq == 'PEDRA' \
            or esc_jog == 'TESOURA' and esc_maq == 'PAPEL':
            print(f'Jogador escolheu {esc_jog} e a Máquina escolheu {esc_maq}. Resultado: Você Ganhou!!!')
            jogador_vitorias += 1
    elif esc_jog == esc_maq:
        print(f'Jogador escolheu {esc_jog} e a Máquina escolheu {esc_maq}. Resultado: Empate!!!')
        jogador_vitorias += 1
        maquina_vitorias += 1
    else:
        print(f'Jogador escolheu {esc_jog} e a Máquina escolheu {esc_maq}. Resultado: Máquina Ganhou!!!')
        maquina_vitorias += 1

    print('=' * 30)
    print(f'Vitórias do jogador: {jogador_vitorias}')
    print(f'Vitórias da máquina: {maquina_vitorias}')
    print('=' * 30)

    esc_jog = str(input('Deseja jogar novamente? [S/N]\n')).strip().upper()
    if esc_jog[0] == 'S':
        pass
    elif esc_jog[0] == 'N':
        break
    else:
        break'''

'''def opção_jogador():
    while True:
        esc_jog = str(input('Escolha pedra, papel ou tesoura:\n')).strip().upper()
        if esc_jog == '':
            print('Opção Inválida.')
        elif any(c.isdigit() for c in esc_jog):
            print('Opção Inválida.')
        elif esc_jog not in ['PEDRA', 'PAPEL', 'TESOURA']:
            print('Opção Inválida.')
        else:
            return esc_jog
        
jogador = opção_jogador()
print(jogador)'''

'''def validacao_de_continuiade():
    while True:
        r = str(input('Deseja continuar? [S/N]\n')).strip().upper()
        if r == '':
            print('Opção Inválida.')
        elif any(c.isdigit() for c in r):
            print('Opção Inválida.')
        elif r not in ['S','SIM', 'N', 'NÃO', 'NAO']:
            print('Opção Inválida.')
        else:
            return r

r = validacao_de_continuiade()
print(r)'''

'''def validacao_de_numero():
    while True:
        try:
            num = int(input('Qual o número a ser digitado?\n'))
            if num < 0 or num > 10:
                print('Opção Inválida.')
            else:
                return num
        except ValueError:
            print('Opção Inválida.')

num = validacao_de_numero()
print(num)'''

'''def validacao_de_numero():
    while True:
        try:
            num = float(input('Qual o número a ser digitado?\n'))
            if num < 0 or num > 10:
                print('Opção Inválida.')
            else:
                return num
        except ValueError:
            print('Opção Inválida.')

num = validacao_de_numero()
print(num)'''

#módulos e pacotes
#surgiu na década de 60
#foco: dividir um programa grande
#foco: aumentar a legibilidade
#foco: facilitar a manutenção

#duder objects - duplo underscore - duplo underline
# atributos/métodos mágicos - variáveis/funções
#__init__
#__name__
#__main__
#__file__
#__doc__


#módulo os

'''import os
#verificar um arquivo existe
print(os.path.exists('texto.py'))
print(os.path.exists('teste.py'))

#verificar se um diretorio existe
print(os.path.exists('ex115_lib'))
print(os.path.exists('ex115_lib/sistema.py'))

#criando arquivos
os.mkdir('olamundo.py')


# Abrir
f = open('myfile.txt')


# Ler
f = open('myfile.txt')
print(f.read())


# Escrever
f = open('myfile.txt', 'w')


# Deletar
import os
os.remove('myfile.txt')
os.rmdir()


# Verificar se o diretório existe
import os
if os.path.isdir("diretorio"):
    print("O diretório existe!")
else:
    print("O diretório não existe!")


# Verificar se o arquivo existe
import os
if os.path.isfile('myfile.txt'):
    f = open('myfile.txt')
else:
    print('Não existe.')


# Criar novo diretório
newpath = r'C:\Program Files\arbitrary'
if not os.path.exists(newpath):
    os.makedirs(newpath)'''

'''from pydf import generate_pdf

pdf = generate_pdf('<h1>Meu pdf gerado com python</h1>')
with open('meuarquivo.pdf', 'wb') as f:
    f.write(pdf)'''

#mundo 4 orientação a objetos
#representar elementos do mundo real nos sistemas computacionais
#elementos - objetos
# C - Confiável - Isolamento entre as partes gera algo mais seguro. Ao alterar uma parte, nenhuma das outras é afetada. 
# O - Oportuno - Ao dividir tudo em partes, cada uma delas pode ser desenvolvida dem paralelo.
# M - Manutenível - Atualizar é mais fácil. Uma pequena alteração vai beneficiar todas as partes relacionadas.
# E - Extensível - Um sistema não deve ser estático. Tudo deve mudar e crescer para permanecer útil.
# R - Reutilizável - Objetos que foram criados para um sistema, pode ser aproveitados em outros sistemas.
# N - Natural - Mais fácil de entender. Maior atenção às funcionalidades do que aos detalhes de implementação.

# o que é um objeto? - Coisa material ou abstrata que é feita a partir de uma classe e pode ser descrita por meio de suas atributos,
# métodos e estado atual.

# o que é uma classe? - Formato a ser seguido sempre que eu quiser fazer objetos do mesmo tipo, com mesmas características, ou comportamentos.
# Nome da classe > Características (Atributos) > Funcionalidade (Métodos)

# quando acontece um instaciamento? - Seguir o padrão definido na classe para poder fazer o objeto.

# sabe definir o estado de um objeto? - Conjunto de valores de um objeto ao passar do tempo.


# Objetos são Variáveis evoluídas - além de guardar dados, podem executar funcionalidades.

