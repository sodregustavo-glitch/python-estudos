
#Módulo I: Estruturas Condicionais (if, elif, else)
#Este módulo exercita o controle de fluxo decisório, base de todo processamento algorítmico condicional.

#Questão 1. Desenvolva um programa que solicite a idade do usuário e classifique-o em: menor de idade (inferior a 18 anos), adulto (18 a 59 #anos) ou idoso (60 anos ou mais). Utilize apenas estruturas if/elif/else.

'''from pacotes import *

while True:
    idade = validacao_de_número(int, 'Digite a sua idade: ', 'Idade Cdastrada.', 'Operação Inválida. Tente Novamente.', 0, 120)
    if idade < 18:
        print('Você é classificado como: Menor de Idade.')
    elif idade >= 18 and idade <= 59:
        print('Você é classificado como: Adulto.')
    else:
        print('Você é classificado como: Idoso.')
    r = validacao_de_continuidade('Deseja pedir a idade de mais alguém? [S/N]: ')
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado. Volte Sempre!')
        break'''

#Questão 2. Construa um programa que receba três números distintos e informe, por meio de estruturas condicionais encadeadas, qual é o maior e #qual é o menor deles.

'''from pacotes import *

maior = menor = 0
for x in range(1, 4):
    n = validacao_de_número(int, f'Digite o {x}º número: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.')
    if x == 1:
        maior = menor = n
    if n > maior:
        maior = n
    elif n < menor:
        menor = n

print(maior)
print(menor)'''

#Questão 3. Elabore um programa que receba um número inteiro. Se for positivo, verifique se é par ou ímpar. Se for negativo, exiba apenas uma #mensagem de alerta. Se for zero, informe sua neutralidade.

'''from pacotes import *

while True:
    n = validacao_de_número(int, 'Digite um número: ', 'Número Cadastrado', 'Número Inválido')
    if n == 0:
        print(f'{n} é um Número Neutro.')
    elif n > 0:
        print(f'{n} é um Número Positivo.')
        if n % 2 == 0:
            print(f'{n} é um Número Par.')
        else:
            print(f'{n} é um Número Ímpar.')
    else:
        print(f'{n} é um Número Negativo.')
    r = validacao_de_continuidade('Deseja ver outro número? [S/N]: ')
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado. Volte Sempre!')
        break'''

#Questão 4. Implemente um conversor de notas numéricas para conceitos: A (9,0–10,0), B (7,0–8,9), C (5,0–6,9), D (3,0–4,9), F (0–2,9). Valide #entradas fora do intervalo com uma mensagem de erro específica.

'''from pacotes import *

notas = []
for x in range(1, 6):
    nota = validacao_de_número(float, f'Digite a {x}ª nota: ', 'Nota Cadastrada.', 'Nota Inválida. Tente Novamente.', 0, 10)
    notas.append(nota)

for i, j in enumerate(notas):
    if j >= 0 and j <= 2.9:
        notas[i] = 'E'
    elif j >= 3.0 and j <= 4.9:
        notas[i] = 'D'
    elif j >= 5.0 and j <= 6.9:
        notas[i] = 'C'
    elif j >= 7.0 and j <= 8.9:
        notas[i] = 'B'
    else:
        notas[i] = 'A'

print(notas)'''

#Questão 5. Crie um programa eleitoral que, dado o ano de nascimento de uma pessoa e o ano atual, determine se ela: não pode votar (menor de #16), voto facultativo (16–17 ou 70+), ou voto obrigatório (18–69).

'''from pacotes import *
from datetime import date

ano_atual = date.today().year

ano_nasc = validacao_de_número(int, 'Digite seu ano de nascimento: ', 'Ano de Nascimento Cadastrado.', 'Ano de Nascimento fora do escopo do programa. Tente Novamente.', 1920, ano_atual)

idade = ano_atual - ano_nasc
if idade >= 18 and idade <= 69:
    print(f'{idade}: Voto Obrigatório.')
elif idade == 16 or idade == 17 or idade > 70:
    print(f'{idade}: Voto Facultativo.')
else:
    print(f'{idade}: Não Pode Votar.')'''

#Questão 6. Escreva um programa que receba três valores representando lados de um triângulo. Primeiro valide a desigualdade triangular (a soma #de quaisquer dois lados deve ser maior que o terceiro). Em seguida, classifique-o em equilátero, isósceles ou escaleno.

'''from pacotes import *

l1 = validacao_de_número(int, 'Digite o tamanho do 1º lado do triângulo: ', 'Tamanho Cadastrado', 'Tamanho Inválido. Tente Novamente', 1)
l2 = validacao_de_número(int, 'Digite o tamanho do 2º lado do triângulo: ', 'Tamanho Cadastrado', 'Tamanho Inválido. Tente Novamente', 1)
l3 = validacao_de_número(int, 'Digite o tamanho do 3º lado do triângulo: ', 'Tamanho Cadastrado', 'Tamanho Inválido. Tente Novamente', 1)

if l1 + l2 > l3 and l2 + l3 > l1 and l3 + l1 > l2:
    print('O Triângulo é válido.')
    if l1 == l2 == l3:
        print('E contém todos os lados iguais, potanto: Equilátero.')
    elif l1 == l2 or l2 == l3 or l3 == l1:
        print('E contém dois lados iguais, portanto: Isóceles.')
    else:
        print('E não possui nenhuma lado igual, portanto: Escaleno.')
else:
    print('Triângulo Impossível.')'''

#Questão 7. Simule uma calculadora simples: receba dois números e um operador (+, -, *, /). Execute a operação correspondente. Trate a divisão #por zero como um caso especial com mensagem apropriada.

"""from pacotes import *

n1 = validacao_de_número(int, 'Digite o 1º número: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.')
n2 = validacao_de_número(int, 'Digite o 2º número: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.')

operador = validacao_de_número(int, '''
Digite a opção do Operador desejado para a equação:
[1] Soma (+)
[2] Subtração (-)
[3] Multiplicação (*)
[4] Divisão (/)

Opção: ''', 'Operador Cadastrado.', 'Operado Inválido. Tente Novamente.')

if operador == 1:
    print(f'A soma dos números é igual a: {n1 + n2}')
elif operador == 2:
    print(f'A subtração dos números é igual a: {n1 - n2}')
elif operador == 3:
    print(f'A multiplicação dos números é igual a: {n1 * n2}')
else:
    if n2 != 0:
        print(f'A divisão dos dois números é igual a: {n1 / n2:.2f}')
    else:
        print('Erro: divisão por zero não é permitida.')"""

#Questão 8. Construa um programa que receba uma letra e determine se é vogal ou consoante. O programa deve aceitar tanto maiúsculas quanto #minúsculas. Rejeite números, espaços ou caracteres especiais.

'''from pacotes import *
import re

while True:
    letra = str(input('Digite uma letra alfabeto (A-Z): ')).strip()
    if len(letra) == 1 and re.match(r'[a-zA-Z]', letra):
        if letra in ['AEIOUaeoiu']:
            print('A letra digitada é uma vogal.')
            break
        else:
            print('A letra digitada é uma consoante.')
            break
    else:
        print('Digite apenas UMA letra. Acentos, números e símbolos não são permitidos.')'''

#Questão 9. Implemente uma calculadora de imposto de renda simplificada sobre um salário: isento (até R$ 2.259,20), alíquota de 7,5% (até R$ 2.#826,65), 15% (até R$ 3.751,05), 22,5% (até R$ 4.664,68) e 27,5% (acima). Exiba o valor do imposto e o salário líquido.

'''from pacotes import *

salario = validacao_de_número(float, 'Digite o seu slário atual para o cálculo de IR: R$', 'Salário Cadastrado.', 'Salário Inválido', 1)
calcular_IR(salario)'''

#Questão 10. Desenvolva um resolvedor de equações do segundo grau ($ax^2 + bx + c = 0$). Verifique inicialmente se $a = 0$ (caso em que não é #equação do segundo grau). Calcule o discriminante ($\Delta = b^2 - 4ac$) e informe: duas raízes reais distintas se $\Delta > 0$, uma raiz real #se $\Delta = 0$, ou raízes complexas se $\Delta < 0$.

'''from pacotes import *

a = validacao_de_número(int, 'Digite o termo a da equação: ', 'Termo Cadastrado.', 'Termo Inválido. Tente Novamente.')
b = validacao_de_número(int, 'Digite o termo b da equação: ', 'Termo Cadastrado.', 'Termo Inválido. Tente Novamente.')
c = validacao_de_número(int, 'Digite o termo c da equação: ', 'Termo Cadastrado.', 'Termo Inválido. Tente Novamente.')

print(resolver_equacao_2grau(a, b, c))'''

#Questão 11. Crie um programa que receba três coeficientes de uma equação do segundo grau e informe se as parábolas associadas têm concavidade #voltada para cima ou para baixo, e se possuem raízes reais. Combine condicionais aninhadas de forma legível.

'''from pacotes import *

a = validacao_de_número(int, 'Digite o termo a da equação: ', 'Termo Cadastrado.', 'Termo Inválido. Tente Novamente.')
b = validacao_de_número(int, 'Digite o termo b da equação: ', 'Termo Cadastrado.', 'Termo Inválido. Tente Novamente.')
c = validacao_de_número(int, 'Digite o termo c da equação: ', 'Termo Cadastrado.', 'Termo Inválido. Tente Novamente.')

print(resolver_equacao_2grau_parabolas(a, b, c))'''

#Questão 12. Elabore um programa de autenticação simples: receba um nome de usuário e uma senha. Se o usuário for "admin" e a senha for "1234", #exiba "Acesso total". Se apenas o usuário estiver correto, exiba "Senha incorreta". Caso contrário, exiba "Usuário não encontrado".

'''from pacotes import *

login = str(input('Digite seu login: ')).strip().lower()
senha = str(input('Digite sua senha: ')).strip().lower()

print(autenticacao_login_senha(login, senha)) '''   

#Módulo II: Laços de Repetição (for e while)
#Este módulo introduz a iteração, estrutura fundamental para o processamento sequencial e acumulativo de dados.

#Questão 13. Utilizando um laço for e a função range(), imprima todos os números inteiros de 1 a 100.

'''for x in range(1, 101):
    print(x)'''

#Questão 14. Calcule a soma de todos os números pares no intervalo fechado utilizando um laço for. Não use fórmula matemática direta de #progressão aritmética; force o uso da iteração.

'''from pacotes import *

n1 = validacao_de_número(int, 'Digite um número para iniciar a soma de pares: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 0)
n2 = validacao_de_número(int, 'Digite um número para terminar a soma de pares: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 0)

print(soma_par_loop_for(n1, n2))'''

#Questão 15. Receba um número inteiro positivo do usuário e exiba sua tabuada de multiplicação de 1 a 10, formatada linha por linha (ex: "5 x 3 #= 15"). Valide a entrada.

'''from pacotes import *

num = validacao_de_número(int, 'Digite um número para saber sua taboada: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 1)
print(exibir_tabuada(num))'''

#Questão 16. Implemente o cálculo do fatorial de um número inteiro não-negativo utilizando um laço while. O fatorial de 0 deve ser 1. Rejeite #números negativos.

'''from pacotes import *

num = validacao_de_número(int, 'Digite ume número para saber seu fatorial: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 0)
print(fatorial(num))'''

#Questão 17. Gere os 20 primeiros termos da sequência de Fibonacci utilizando um laço de repetição. Imprima-os separados por vírgula.

'''from pacotes import *

termo = validacao_de_número(int, 'Digite quantos termos você quer ver da sequência de fibinacci: ', 'Quantidade Cadastrada.', 'Quantidade Inválida. Tente Novamente.', 1)

print(fibonacci(termo))'''

#Questão 18. Construa um programa que receba números inteiros do usuário indefinidamente até que o valor 0 seja digitado. Ao término, exiba: a #quantidade de números digitados (excluindo o zero), a soma total e a média aritmética. Use while.

'''from pacotes import *

numeros = []

while True:
    n = validacao_de_número(int, 'Digite um número inteiro positivo (digite 0 para encerrar): ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 0)
    if n == 0:
        break
    else:
        numeros.append(n)

print(f'Você digitou {len(numeros)} números. São eles: {', '.join(map(str, numeros))}.')
print(f'A soma dos números digitados é igual a: {sum(numeros)}.')
print(f'A média dos números digitados é igual a: {sum(numeros) / len(numeros)}.')'''

#Questão 19. Verifique se um número inteiro maior que 1 é primo. Um número é primo se for divisível apenas por 1 e por ele mesmo. Use um laço #for e otimizando ao máximo o intervalo de teste (pense até onde é necessário iterar).

'''from pacotes import *

num = validacao_de_número(int, 'Digite um número para saber se ele é primo: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 1)
print(numero_primo)'''

#Questão 20. Imprima um padrão triangular de asteriscos. A primeira linha contém 1 asterisco, a segunda contém 2, e assim sucessivamente até a #quinta linha. Utilize laços aninhados.

'''from pacotes import *

n = validacao_de_número(int, 'Digite o número de linhas da pirâmide: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 1)
print(piramide(n))'''

#Questão 21. Receba uma string do usuário e conte quantas vogais ela possui. Percorra a string com um laço for, verificando cada caractere.

'''from pacotes import *
#import re

while True:
    a = str(input('Digite qualquer coisa: ')).strip().upper()
    if not a:
        print('Operação Inválida.')
    else:
        break

cont = 0
#if len(a) >= 1 and re.match(r'[a-z]', a):
for x in a:
    if x in 'AEIOUÁÉÍÓÚÀÈÌÒÙÂÊÎÔÛÃÕÄËÏÖÜ':
        cont += 1
print(f'Dentro do que você digitou há {cont} vogais.')'''

#Questão 22. Implemente um jogo de adivinhação: o computador sorteia um número entre 1 e 100 (use o módulo random). O usuário insere palpites, #e o programa responde se o número correto é maior ou menor. O laço termina quando o usuário acerta. Exiba o número de tentativas. Use while.

'''from pacotes import *
from random import randint

pc = randint(1, 100)

while True:
    p1 = validacao_de_número(int, 'Tente adivinhar o número escolhido entre 1 e 100: ', '', 'Número fora do intervalo.', 1, 100)
    veredito = jogo_adivinhacao(p1, pc)
    if veredito == 'S':
        break'''

#Questão 23. Imprima todos os números perfeitos entre 1 e 1000. Um número perfeito é aquele cuja soma de seus divisores próprios (excluindo ele #mesmo) é igual ao próprio número. Exemplo: 6 = 1 + 2 + 3.

'''nums = []
for x in range(1, 1001):
    soma = 0
    for y in range(1, x):
        if x % y == 0:
            soma += y
    if soma == x:
        nums.append(x)

print(f'Há um total de {len(nums)} número perfeitos (aquele cuja soma de seus divisores próprios, excluindo ele mesmo, é igual ao próprio número).')
print(f'São eles: {', '.join(map(str, nums))}.')'''

#Questão 24. Receba uma string e imprima-a invertida, caractere por caractere, utilizando um laço. Não utilize fatiamento de passo negativo([::-1]).

'''a = ''

while True:
    b = str(input('Digite qualquer coisa: ')).strip().lower()
    if not b:
        print('Operação Inválida.')
    else:
        break

for x in range(len(b) - 1, -1, -1):
    a += b[x]

print(f'Você digitou: {b}')
print(f'O inverso é: {a}')'''

#Módulo III: Estruturas de Dados (Listas, Tuplas e Dicionários)
#Aqui transitamos da manipulação de valores escalares para a agregação estruturada de dados, diferenciando mutabilidade, indexação e mapeamento #chave-valor.

#Questão 25. Solicite ao usuário que digite 5 números inteiros, armazenando-os em uma lista. Exiba a lista completa, a soma dos elementos, o #maior valor e o menor valor. Use apenas estruturas condicionais e laços; evite as funções sum(), max() e min().

'''from pacotes import *

lista = []

for x in range(1, 6):
    n = validacao_de_número(int, f'Digite o {x}º número: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 1)
    lista.append(n)

print(f'A lista completa dos números: {', '.join(map(str, lista))}.')
soma = 0
for a in lista:
    soma += a
print(f'A soma dos algarismos presente na lista é igual a: {soma}.')
maior = menor = 0
for i, v in enumerate(lista):
    if i == 0:
        maior = menor = v
    else:
        if v > maior:
            maior = v
        elif v < menor:
            menor = v
print(f'O maior número da lista é: {maior}. E, o menor número da lista é: {menor}.')'''

#Questão 26. Dada uma lista de 10 números inteiros (solicitados ao usuário), crie uma nova lista contendo apenas os elementos pares da lista #original.

'''from pacotes import *

lista = []

for x in range(1, 11):
    n = validacao_de_número(int, f'Digite o {x}º número: ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 1)
    lista.append(n)

pares = []
for x in lista:
    if x % 2 == 0:
        pares.append(x)

print(f'A lista original de número é: {', '.join(map(str, lista))}.')
print(f'Os número pares da lista são: {', '.join(map(str, pares))}.')'''

#Questão 27. Receba uma lista de strings e identifique qual é a mais longa e qual é a mais curta. Se houver empate em tamanho, exiba o primeiro #encontrado.

'''from pacotes import *

lista = []

for x in range(1, 6):
    texto = validacao_string(f'{x}º: Digite qualquer coisa: ', 'Texto Vazio. Tente Novamente.')
    lista.append(texto)

maior = menor = ''
for i, v in enumerate(lista):
    if i == 0:
        maior = menor = v
    else:
        if len(v) > len(maior):
            maior = v
        elif len(v) < len(menor):
            menor = v

if len(maior) == len(menor):
    print(f'Os textos tem mesmo número de caracteres e o primeiro a aparecer foi: {maior}')
else:
    print(f'O maior texto da lista é: {maior}')
    print(f'O menor texto da lista é: {menor}')'''

#Questão 28. Implemente um programa que receba uma lista de números e remova todos os elementos duplicados, mantendo a ordem original de #primeira aparição. Não utilize a estrutura set para resolver.

'''from pacotes import *

lista = []

while True:
    n = validacao_de_número(int, 'Digite um número qualquer (0 para encerrar): ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.')
    if n == 0:
        print('Interação Encerrada.')
        break
    else:
        lista.append(n)

lista2 = []
for i, v in enumerate(lista):
    if i == 0:
        lista2.append(v)
    else:
        if v not in lista2:
            lista2.append(v)

print(f'A lista original é a seguinte: {', '.join(map(str, lista))}.')
print(f'A lista sem duplicatas, mantendo a ordem original dos números: {', '.join(map(str, lista2))}.')'''

#Questão 29. Escreva uma função (ou programa principal, se ainda não dominou funções) que inverta uma lista de números manualmente, utilizando #um laço. Não use reverse(), reversed() ou fatiamento de passo negativo.

'''from pacotes import *

lista = []

while True:
    n = validacao_de_número(int, 'Digite um número qualquer (0 para encerrar): ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.')
    if n == 0:
        print('Interação Encerrada.')
        break
    else:
        lista.append(n)

print(f'A lista original é: {', '.join(map(str, lista))}.')

for i in range(len(lista) // 2):
    j = len(lista) - 1 - i
    lista[i], lista[j] = lista[j], lista[i]

print(f'A lista invertida é: {', '.join(map(str, lista))}.')'''

#Questão 30. Simule uma estrutura de pilha (stack): o usuário pode "empilhar" (adicionar ao final) ou "desempilhar" (remover do final) números #inteiros. Implemente um menu simples usando while. Exiba o estado da pilha e o elemento no topo após cada operação.

"""from pacotes import *

pilha = []

while True:
    opcao = validacao_de_número(int, '''O que deseja fazer?
[1] Empilhar (adicionar número)
[2] Desempilhar (remover do topo)
[3] Sair
Opção: ''', 'Opção Cdastrada.', 'Opção Inválida. Tente Novamente.', 1, 3)
    
    if opcao == 1:
        n = validacao_de_número(int, 'Digite um número: ', '', '')
        pilha.append(n)
        print(f'{n} empilhado.')
        
    elif opcao == 2:
        if not pilha:
            print('Pilha vazia! Nada para desempilhar.')
        else:
            removido = pilha.pop()
            print(f'{removido} desempilhado.')
            
    elif opcao == 3:
        print('Encerrando.')
        break
    
    if pilha:
        print(f'Pilha: {pilha}')
        print(f'Topo: {pilha[-1]}')
    else:
        print('Pilha vazia.')
    print()"""

#Questão 31. Crie uma tupla contendo os nomes dos 12 meses do ano. Solicite um número inteiro ao usuário entre 1 e 12 e retorne o mês #correspondente. Trate entradas inválidas com mensagem apropriada.

'''from pacotes import *

meses = ('Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro')

while True:
    mês = validacao_de_número(int, 'Digite um número de 1 a 12 para saber qual o mês: ', '', 'Número fora do intervalo permitido. Tente Novamente.', 1, 12)
    print(f'O número {mês} corresponde ao mês {meses[mês - 1]} do calendário.')
    print()
    r = validacao_de_continuidade('Deseja pedir outro número? [S/N]: ')
    print()
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado! Volte Sempre!')
        break'''

#Questão 32. Receba duas coordenadas bidimensionais como tuplas, por exemplo, (x1, y1) e (x2, y2). Calcule e exiba a distância euclidiana entre #os dois pontos, dada por $\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$.

'''from pacotes import *
from math import sqrt

ponto1 = validacao_de_número(float, 'Digite um número: ', '', ''), validacao_de_número(int, 'Digite um número: ', '', '')
x1, y1 = ponto1
ponto2 = validacao_de_número(float, 'Digite um número: ', '', ''), validacao_de_número(int, 'Digite um número: ', '', '')
x2, y2 = ponto2

DistEuclidiana = sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f'A distância euclidiana das coordenadas {ponto1} e {ponto2} é igual a: {DistEuclidiana:.2f}')'''

#Questão 33. Implemente um cadastro de alunos usando dicionários. A chave é o nome do aluno; o valor é uma tupla contendo idade e curso. #Permita ao usuário: (a) adicionar aluno, (b) consultar dados de um aluno, (c) remover aluno, (d) listar todos. Use um menu com while.

"""from pacotes import *

cadastro = {}

while True:
    print()
    print('''Escolha uma das opções a seguir:
[1] Adicionar Aluno
[2] Consultar Aluno
[3] Remover Aluno
[4] Consultar Cadastros''')
    opção = validacao_de_número(int, '\nDigite a opção: ','', 'Opção Inválida. Tente Novamente.', 1, 4)
    if opção == 1:
        nome, idade, curso = adicionar_aluno()
        cadastro[nome] = (idade, curso)
    elif opção == 2:
        if not cadastro:
            print('Não há cadastros no sistema. Comece cadastrando um aluno.')
        else:
            consultar_aluno(cadastro)
    elif opção == 3:
        if not cadastro:
            print('Não há cadastros no sistema. Comece cadastrando um aluno.')
        else:
            remover_aluno(cadastro)
    else:
        if not cadastro:
            print('Não há cadastros no sistema. Comece cadastrando um aluno.')
        else:
            consultar_cadastros(cadastro)
    print()
    r = validacao_de_continuidade('Deseja continuar? [S/N]: ')
    if r in ['NAO', 'NÃO', 'N']:
        print()
        print('Programa Encerrado. Volte Sempre!')
        break"""

#Questão 34. Receba uma frase do usuário e construa um dicionário de frequências: cada chave é uma palavra; o valor é o número de ocorrências #dessa palavra na frase. Ignore diferenças entre maiúsculas e minúsculas.

'''from pacotes import *

dicio = {}

frase = validacao_string('Digite uma frase: ', 'Frase Cadastrada.', '')
palavras = frase.split()
for p in palavras:
    dicio[p] = palavras.count(p)

print(dicio)'''

#Questão 35. Receba uma lista de dicionários, onde cada dicionário representa um produto com campos nome, preco e quantidade. Calcule e exiba o #valor total do estoque ($\sum$ preço × quantidade).

'''from pacotes import *

estoque = {}

while True:
    nome, preço, quantidade = validacao_nome('Digite o nome do produto: ', 'Produto Cadastrado.', 'Nome do produto de conter ao menos uma letra.', validador=lambda x: len(x) > 0 and any(c.isalpha() for c in x)), validacao_de_número(float, 'Digite o valor do produto: ', 'Valor Cadastrado.', 'Valor Inválido. Tente Novamente.', 0), validacao_de_número(int, 'Digite a quantidade em estoque: ', 'Quantidade Cadastrada.', 'Quantidade Inválida. Tente Novamente.', 0)
    estoque[nome] = (preço, quantidade)
    print()
    r = validacao_de_continuidade('Deseja cadastrar outro produto? [S/N]: ')
    print()
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa de cadastro encerrado.')
        break

valor_total_estoque = 0
for k, v in estoque.items():
    vte = v[0] * v[1]
    valor_total_estoque += vte

print(f'{'Nº:':<5}{'Produto:':<30}{'Preço:':>15}{'Quantidade:':>20}')
for i, (k, v) in enumerate(estoque.items()):
    print(f'{i + 1:<5}{k:<30}{'R$':>11}{v[0]:<5.2f}{v[1]:>13}')
print()
print(f'O valor total do estoque é: R${valor_total_estoque:.2f}')'''

#Módulo IV: Funções e Integração Conceitual
#O módulo final concentra a abstração procedural, exigindo que os conceitos anteriores sejam encapsulados em unidades reutilizáveis e #parametrizáveis.

#Questão 36. Defina uma função chamada eh_par(n) que receba um inteiro e retorne True se for par e False caso contrário. Escreva um programa #principal que utilize essa função para imprimir todos os números pares de 1 a 20.

'''from pacotes import *    

for x in range(1, 21):
    if número_par(x) == False:
        pass
    else:
        print(f'O número {x} é par? Resposta: {número_par(x)}')'''

#Questão 37. Crie uma função calcula_media(lista) que receba uma lista de números e retorne a média aritmética. Se a lista estiver vazia, #retorne 0 (zero) para evitar divisão por zero.

'''from pacotes import *

valores = []
    
while True:
    n = validacao_de_número(int, 'Digite um número inteiro positivo: ', 'Número Cadastrado.', '0 ou númros negativos não são válidos.', 1)
    valores.append(n)
    print()
    r = validacao_de_continuidade('Deseja adicionar outro número? [S/N]: ')
    print()
    if r in ['NAO', 'NÃO', 'N']:
        print('Cadastro de números encerrado.')
        break

print()
print(f'Os valores da lista são: {', '.join(map(str, valores))}.')
print(calcula_media(valores))'''

#Questão 38. Implemente encontra_max_min(lista) que retorne uma tupla (maximo, minimo). Resolva manualmente, sem utilizar as funções built-in #max() e min().

'''from pacotes import  *

valores = []
    
while True:
    n = validacao_de_número(int, 'Digite um número: ', 'Número Cadastrado.', '')
    valores.append(n)
    r = validacao_de_continuidade('Deseja adicionar outro número? [S/N]: ')
    print()
    if r in ['NAO', 'NÃO', 'N']:
        print('Cadastro de números encerrado.')
        break

print()
print(f'O maior e menor valores, respectivamente, são: {encontra_max_min(valores)}')'''

#Questão 39. Construa uma função conta_vogais(texto) que retorne duas informações: a quantidade total de vogais, e uma lista das vogais #distintas encontradas (sem repetição). Retorne uma tupla com esses dois valores.

'''from pacotes import *

texto = validacao_string('Digite uma frase: ', 'Frase Cadastada.', 'Ocorreu um erro. Tente Novamente.', validador=lambda x: len(x) > 0 and any(c.isalpha() for c in x))

print(conta_vogais(texto))'''

#Questão 40. Desenvolva uma função eh_primo(n) que retorne um valor booleano. Em seguida, use-a em um programa principal para listar todos os #números primos no intervalo.

'''from pacotes import *

'Fiz de uma forma diferente.'

while True:
    n = validacao_de_número(int, 'Digite um número para saber se é primo (valores iguais ou acima de 1): ', 'Número Cadastrado.', 'Número Inválido. Tente Novamente.', 1)
    print()
    print(numero_primo(n))
    print()
    r = validacao_de_continuidade('Deseja averiguar outro número? [S/N]: ')
    print()
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado. Volte Sempre!')
        break'''

#Questão 41. Defina inverte_string(s) que retorne a string invertida. Não use fatiamento de passo negativo. Implemente a lógica com um laço ou #com manipulação indexada.

'''from pacotes import *

string = validacao_string('Digite qualquer coisa: ', 'String Cadastrada.', 'Operação Inválida. Tente Novamente.', validador=lambda x: len(x) > 0 and any(c.isalpha() for c in x))
print()
print(f'A string invertida é a seguinte: {inverte_string(string)}')'''

#Questão 42. Crie agrupa_por_paridade(lista) que receba uma lista de inteiros e retorne um dicionário com exatamente duas chaves: 'pares' e #'impares', mapeando cada uma para sua respectiva sublista.

'''from pacotes import *
from random import randint

valores = []
for x in range(10):
    if x not in valores:
        valores.append(randint(1, 100))

print()
print(f'A lista com os valores é a seguinte: {valores}')
print()
print(f'Aqui estão os valores separados por paridade: \n{agrupa_por_paridade(valores)}')'''

#Questão 43. Implemente calcula_imc(peso, altura) que retorne uma tupla (valor_imc, classificacao). A classificação deve seguir a OMS: baixo #peso (<18,5), normal (18,5–24,9), sobrepeso (25–29,9), obesidade I (30–34,9), obesidade II (35–39,9), obesidade III (≥40). Valide peso e #altura #maiores que zero.

'''from pacotes import *

peso, altura = validacao_de_número(float, 'Digite seu peso: ', 'Peso Cadastrado.', 'Peso Inválido. Tente Novamente.', 0), validacao_de_número(float, 'Digite sua altura: ', 'Altura Cadastrada.', 'Altura Inválida. Tente Novamente.', 0)

print()
print(calcula_imc(peso, altura))'''

#Questão 44. Elabore merge_ordenado(lista1, lista2). Ambas as listas de entrada estão previamente ordenadas. A função deve retornar uma nova #lista também ordenada, contendo todos os elementos. Resolva percorrendo as listas, sem usar sort() ou sorted().

'''from pacotes  import *
from random import sample

lista1 = sample(range(1, 101), 5)
lista2 = sample(range(1, 101), 5)

print(f'Lista 1: {lista1}')
print(f'Lista 2: {lista2}')
print(f'Aqui está a lista final ordenada das duas listas anteriores: {merge_ordenado(lista1, lista2)}')'''

#Questão 45. Defina fibonacci(n) que retorne uma lista com os $n$ primeiros termos da sequência de Fibonacci. Valide que $n > 0$; caso #contrário, retorne uma lista vazia.

'''from pacotes import *

while True:
    n = validacao_de_número(int, 'Digite quantos termos você quer da sequência de Fibonacci: ', 'Número de termos cadastrado.', 'Número de termo inválido. Apenas acima de 0.', 1)
    print()
    print(fibonacci(n))
    r = validacao_de_continuidade('Deseja saber mais termos? [S/N]: ')
    print()
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado. Volte Sempre!')
        break'''

#Questão 46. Crie processa_notas(dic_notas) que receba um dicionário no formato {aluno: [nota1, nota2, nota3]}. Retorne um novo dicionário 
#{aluno: media}. Utilize funções auxiliares se necessário para manter a modularidade.

'''from pacotes import *

alunos = {}

while True:
    nome, nota1, nota2, nota3 = validacao_nome('Digite o nome do aluno: ', 'Nome Cadastrado.', 'Nome não pode conter números, caracteres especiais ou ser vazio.', validador=lambda x: len(x) > 0 and not any(c.isdigit() for c in x)), validacao_de_número(float, 'Digite a primeira nota do aluno: ', 'Nota Cadastrada.', 'Nota Inválida. Tente Novamente.', 1, 10), validacao_de_número(float, 'Digite a segunda nota do aluno: ', 'Nota Cadastrada.', 'Nota Inválida. Tente Novamente.', 1, 10), validacao_de_número(float, 'Digite a terceira nota do aluno: ', 'Nota Cadastrada.', 'Nota Inválida. Tente Novamente.', 1, 10)
    alunos[nome] = [nota1, nota2, nota3]
    print()
    r = validacao_de_continuidade('Deseja adicionar outro aluno? [S/N]: ')
    if r in ['NAO', 'NÃO', 'N']:
        print()
        print('Programa Encerrado. VOlte Sempre!')
        break

print(processa_notas(alunos))'''

#Questão 47. Implemente valida_senha(senha) que verifique se uma senha atende aos critérios: mínimo 8 caracteres, pelo menos uma letra #maiúscula, uma minúscula e um dígito numérico. Retorne True se válida; caso contrário, retorne False e uma string explicando o erro específico #(pode usar uma tupla para retornar ambos).

'''from pacotes import * 

while True:
    print()
    senha = validacao_string('Digite uma senha: ', 'Passo Concluído.', 'Algo deu Errado. Tente Novamente.', validador=lambda x: len(x) > 0 and any(c.isalpha() for c in x))
    print()
    if valida_senha(senha) in ['Senha Cadastrada com Sucesso!']:
        print('Senha Cadastrada com Sucesso!')
        break'''


'''from pacotes import *   

while True:
    senha = validacao_string('Digite uma senha: ', 'Passo Concluído.', 'Algo deu errado. Tente Novamente.', validador=lambda x: len(x) > 0 and any(c.isalpha() for c in x))
    resultado = valida_senha(senha)
    if resultado is True:
        print('Senha cadastrada com sucesso!')
        break
    else:
        print(resultado[1])'''

#Questão 48. Construa remove_duplicados(lista) que remova elementos duplicados mantendo a ordem original, sem utilizar set. Retorne a nova #lista.

'''from pacotes import *
from random import randint


lista = []
for x in range(10):
    lista.append(randint(1, 10))

print(lista)
print(remove_duplicados(lista))'''

#Questão 49. Defina matriz_identidade(n) que retorne uma matriz identidade de ordem $n \times n$ representada como lista de listas. Uma matriz #identidade tem 1 na diagonal principal e 0 nas demais posições. Valide $n > 0$.

'''from pacotes import *

n = validacao_de_número(int, 'Digite o número de linhas e colunas da matriz: ', '', '0 é Inválido.', 1)
matriz = matriz_identidade(n)
for linha in matriz:
    print(linha)'''

#Questão 50. Capstone (projeto integrador): desenvolva um sistema de caixa eletrônico simplificado. Use um dicionário para armazenar clientes 
#(nome: saldo). Implemente as seguintes funções: cadastrar_cliente, depositar, sacar (validando saldo suficiente), consultar_saldo e #listar_clientes. O programa principal deve apresentar um menu iterativo (while) e utilizar todas as estruturas estudadas: condicionais, laços, #listas e dicionários.

"""from pacotes import *

clientes = {}

while True:
    print('''Qual ação deseja realizar
[1] Cadastrar cliente
[2] Depositar
[3] Sacar
[4] Consultar saldo
[5] Listar clientes
[6] Sair
''')
    opcao = validacao_de_número1(int, 'Digite a opção: ', min=1, max=6)
    if opcao is None:
        continue
    elif opcao == 1:
        cadastrar_cliente(clientes)
    elif opcao == 2:
        if existe_cliente(clientes):
            depositar(clientes)
    elif opcao == 3:
        if existe_cliente(clientes):
            sacar(clientes)
    elif opcao == 4:
        if existe_cliente(clientes):
            consultar_saldo(clientes)
    elif opcao == 5:
        if existe_cliente(clientes):
            listar_clientes(clientes)
    elif opcao == 6:
        print('Encerrando sistema...')
        break"""



a = {'alunos': [], 'notas': []}
a['alunos'].append('a')
a['notas'].append(9.0)
a['alunos'].append('b')
a['notas'].append(8.5)
a['alunos'].append('c')
a['notas'].append(6.9)
print(a)

media = sum(a['notas']) / len(a['notas'])
print(f'{media:.2f}')

alunos = []
for alu, n in zip(a['alunos'], a['notas']):
    alunos.append((alu, n))
print(alunos)
print(f'Alunos aprovados:')
for i, v in enumerate(alunos):
    if v[1] >= 7.0:
        print(f'{v[0]}: {v[1]}')