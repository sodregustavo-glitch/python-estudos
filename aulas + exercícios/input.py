#Programa feito para você!!!
#from time import sleep
#print('-=-' * 10)
#print('\033[1;31mUma Mensagem Especial!!!\033[m')
#print('-=-' * 10)

#n1 = str(input('Qual o seu primeiro nome? ')).strip().capitalize()
#n2 = str(input('Qual o seu segundo nome? ')).strip().capitalize()
#n3 = str(input('Qual o seu terceiro nome? ')).strip().capitalize()

#print('Pronta para sua mensagem?')
#sleep(3)
#print('Sim?')
#sleep(3)
#if n1 == 'Caterine' and n2 == 'Holanda' and n3 == 'Barroso':
#    print('\033[1;31mEu te amo!!!\033[m')

#1
"""print('=' * 27)
print('Mensagem de Boas Vindas!!!')
print('=' * 27)
msg = str(input('''Olá, seja bem vindo ao Mundo de Python 3. Qual o seu nome?
R: '''))
print(f'Seja muito bem vindo {msg}, estamos torcendo por você nessa jornada!!!')"""

#2
"""from datetime import date
nome = 'Gustavo'
ano = int(input('''Qual o ano em que você nasceu?
R: '''))
ano0 = date.today().year
print(f'De acordo com meus cálculos, você fez ou fará {ano0 - ano} anos este ano.')"""

#3
'''print('=' * 15)
print('Par ou Ímpar?')
print('=' * 15)
num = int(input('Digite um número inteiro: '))
if num % 2 == 0:
    print('O número que você digitou é par.')
elif num % 2 == 1:
    print('O número que você digitou é ímpar.')'''

#4
'''print('=' * 25)
print('Calculando sua média!')
print('=' * 25)
n1 = float(input('Qual a sua primeira nota? '))
n2 = float(input('Qual a sua segunda nota? '))
n3 = float(input('Qual a sua nota de trabalho? '))
media = (n1 + n2 + n3) / 3
if media >= 7.0:
    print(f'Sua média foi de {media:.1f}, e você está aprovado.')
elif media >= 5.0:
    print(f'Sua média foi de {media:.1f}, e você está de recuperação.')
else:
    print(f'Sua média foi de {media:.1f}, e você está reprovado.')'''

#5
'''print('=' * 20)
print('Taboada do números.')
print('=' * 30)
k = int(input('Digite um número para ver sua taboada: '))
for i in range(1, 11):
    print(f'{k} x {i:1} = {k * i}')
print(f'Esta é a taboada do número {k}.')

#6
texto = str(input('Digite uma palavra ou frase: ')).strip().lower()
vogais = 'aeiou'
contador = 0
for letra in texto:
    if letra in vogais:
        contador += 1
print(f'O texto "{texto}" contém {contador} vogais.')
vogais_encontradas = set()
for letra in texto:
    if letra in vogais:
        vogais_encontradas.add(letra)
if vogais_encontradas:
    print(f'Vogais encontradas: {', '.join(sorted(vogais_encontradas))}')'''

#EXERCÍCIOS DE FOR E WHILE

#1. Faça um programa que peça uma nota, entre zero e dez.
# Mostre uma mensagem caso o valor seja inválido e continue pedindo até que o usuário informe um valor válido.

"""n = int(input('Digite uma nota entre 0 e 10: '))
while n not in range(0, 11):
    n = int(input('Nota Inválida, por favor, digie=te novamente: '))
print(f'A nota que você digitou é {n}.')"""

#2. Faça um programa que leia um nome de usuário e a sua senha e não aceite a senha igual ao nome do usuário, 
# mostrando uma mensagem de erro e voltando a pedir as informações.

"""userID = str(input('Digite um nome de usuário: '))
senha = str(input('Digite uma senha para seu usuário: '))
while userID == senha:
    senha = str(input('Sua senha é igual ao seu usuário, portanto inválida. Digite outra senha: '))
print('Usuário e senha válidos.')"""

#3. Faça um programa que leia e valide as seguintes informações:
#Nome: maior que 3 caracteres;
#Idade: entre 0 e 150;
#Salário: maior que zero;
#Sexo: 'f' ou 'm';
#Estado Civil: 's', 'c', 'v', 'd';
#Use a função len(string) para saber o tamanho de um texto (número de caracteres).

"""nome = str(input('Digite seu nome (mínimo 4 caracteres): ')).strip().title()
idade = int(input('Digite sua idade: '))
salário = float(input('Digite seu salário: '))
sexo = str(input('Digite seu sexo [M/F]: ')).strip().upper()
estadocivil = str(input('Digite seu estado civil [S/C/D/V]: ')).upper()
print(f'Seu nome é {nome}, tem {idade} anos, ganha {salário:.3f} reais, é do sexo {sexo} e o estado civil é {estadocivil}.')
print(len(nome), len(sexo), len(estadocivil))"""

#4. Supondo que a população de um país A seja da ordem de 80000 habitantes com uma taxa anual de crescimento de 3% 
# e que a população de B seja 200000 habitantes com uma taxa de crescimento de 1.5%. 
# Faça um programa que calcule e escreva o número de anos necessários 
# para que a população do país A ultrapasse ou iguale a população do país B, mantidas as taxas de crescimento.

"""popA = int(input('População do país A: '))
while popA < 0:
    popA = int(input('População do país deve ser maior que 0: '))
taxaA = float(input('Taxa de crescimento do país A: '))

popB = int(input('População do país B: '))
while popB < 0:
    popB = int(input('População do país deve ser maior que 0: '))
taxaB = float(input('Taxa de crescimento da cidade B: '))

ano = 0
while popA < popB:
    ano += 1
    popA = int((1 + (taxaA/100) ) * popA)
    popB = int((1 + (taxaB/100) ) * popB)
    print('Ano %d:' % ano)
    print('Populaçao A: %d' % popA)
    print('População B: %d\n\n' % popB)

print('Ultrapassa no ano:',ano)"""

"""paisA=80000
paisB=200000
ano=0

while paisA<paisB:
    paisA*=1.03
    paisB*=1.015
    ano+=1

print(ano)"""

#5. Faça um programa que imprima na tela os números de 1 a 20, um abaixo do outro. 
# Depois modifique o programa para que ele mostre os números um ao lado do outro.

"""for n in range(1, 21):
    print(n)"""
"""for n in range(1, 21):
    print(n, end=' ')"""

#6. Faça um programa que leia 5 números e informe o maior número, a soma e a média dos números.

"""maior = 0
soma = 0
for n in range(1, 6):
    n = int(input(f'Escreva o {n}° número: '))
    soma += n
    if n == 1:
        maior = n
    elif n > maior:
        maior = n
    else:
        soma += 1
media = float(soma / 5)
print(f'O maior número foi {maior}, a soma é de {soma}, e a média dos números é de {media:.1f}')"""

#7. Faça um programa que imprima na tela apenas os números ímpares entre 1 e 50

"""for n in range(1, 51, 2):
    print(n, end=' ')"""

#8. Faça um programa que receba dois números inteiros 
# e gere os números inteiros que estão no intervalo compreendido por eles.
#Altere o programa anterior para mostrar no final a soma dos números.

"""n1 = int(input('Digite um número: '))
n2 = int(input('Digite um número maior que o primeiro: '))
soma = 0
print(f'Os número compreendidos no intervalo de {n1} e {n2}, são:')
for n in range(n1, n2+1):
    soma += n
    print(n, end=' ')
print(f'\nA soma dos número no intervalo acima é de {soma}.')"""

#9. Desenvolva um gerador de tabuada, capaz de gerar a tabuada de qualquer número inteiro entre 1 a 10.

"""k = int(input('Digite um núemro para saber sua taboada: '))
for c in range(1, 11):
    print(f'{k} x {c:1} = {k * c}')"""

#10. Faça um programa que peça dois números, base e expoente, 
# calcule e mostre o primeiro número elevado ao segundo número.

"""from time import sleep
n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
print(f'Agora vamos calcular {n1} elevado a {n2}.')
sleep(1)
print('Calculando..')
sleep(1)
print(n1 ** n2)"""

#11. Faça um programa que peça 10 números inteiros, 
# calcule e mostre a quantidade de números pares e a quantidade de números ímpares.

"""par = 0
impar = 0
for x in range(1, 11):
    x = int(input(f'Digite o {x}° número: '))
    if x % 2 == 0:
        par += 1
    else:
        impar += 1
print(f'A quantidade de números pares foi {par}.\nA quantidade de números ímpares foi {impar}.')"""

#12. A série de Fibonacci é formada pela sequência 1,1,2,3,5,8,13,21,34,55,... 
# Faça um programa capaz de gerar a série até o n−ésimo termo.

"""n = int(input('Qual termo deseja encontrar: '))
ultimo = 1
penultimo = 1
if n == 1 or n == 2:
    print('1')
else:
    count = 3
    while count <= n:
        termo = ultimo + penultimo
        penultimo = ultimo
        ultimo = termo
        count += 1
    print(termo)"""

"""#n = int(input('Digite o número de termos Fibonacci: '))
n1, n2 = 1, 1
n3 = 0

#for i in range(n):
while n3 < 500:
    print(n1, end=', ')
    n3 = n1
    n1 = n2
    n2 = n3 + n1
print('\nEssa é a sequência numérica com o número de termos pedido.')"""

#13. Faça um programa que calcule o fatorial de um número inteiro fornecido pelo usuário.

"""n = int(input('Insira um número para saber seu fatorial: '))
fatorial = 1

if n < 0:
    print('Não existe fatorial de numeros negativos.')
elif n == 0:
    print(f'o fatorial de {n} e 1')
else:
    for x in range(1, n+1):
        fatorial *= x
    print(f'O fatorial de {n} é: {fatorial}.')"""

#14. Faça um programa que, dado um conjunto de N números, 
# determine o menor valor, o maior valor e a soma dos valores.

"""lista = []
menor = 0
maior = 0
n1 = int(input('Digite quantos números você quer na sua lista: '))
for x in range(1, n1+1):
    n2 = int(input(f'Digite o {x}° número da lista: '))
    lista.append(n2)
    if x == 1:
        menor = n2
        maior = n2
    elif n2 > maior:
        maior = n2
    elif n2 < menor:
        menor = n2
print(f'A soma dos números é igual a {sum(lista)}.')
print(f'O maior valor é {maior}.')
print(f'E o menor valor é {menor}.')"""

#15. Altere o programa de cálculo do fatorial, permitindo ao usuário calcular o fatorial várias vezes 
# e limitando o fatorial a números inteiros positivos e menores que 16.

'''def fatorial(n):
    resultado = 1
    i = 1
    while i <= n:
        resultado = resultado * i
        i = i + 1
    return resultado
while True:
    num = int(input('Digite um número inteiro de 1 a 15 (ou 0 para sair): '))
    if num == 0:
        print('Programa encerrado.')
        break
    if num < 1 or num > 15:
        print('Número fora do intervalo permitido (1‑15).')
        continue
    print(f'{num}! = {fatorial(num)}\n')'''

#16. Faça um programa que peça um número inteiro e determine se ele é ou não um número primo. 
# Um número primo é aquele que é divisível somente por ele mesmo e por 1.

'''n0 = int(input('Digite um número: '))
t = 0
for c in range(1, n0 + 1):
    if n0 % c == 0:
        print(f'\033[33m', end=' ')
        t += 1
    else:
        print(f'\033[31m', end=' ')
    print(f'{c}', end=' ')
print(f'\n\033[mO número {n0} foi divisível {t} vezes.')
if t == 2:
    print(f'E por isso o número {n0} é primo.')
else:
    print(f'E por isso o número {n0} não é primo.')'''

#17. Faça um programa que calcule o mostre a média aritmética de N notas.

'''n1 = int(input('Quantas notas você quer adicionar? '))
notas = []
for c in range(1, n1 + 1):
    n2 = float(input(f'Qual a {c}ª nota? '))
    notas.append(n2)
media = sum(notas) / n1
print(f'A média das notas foi de {media}.')'''

#18. Faça um programa que peça para n pessoas a sua idade, ao final o programa devera 
# verificar se a média de idade da turma varia entre 0 e 25,26 e 60 e maior que 60; 
# e então, dizer se a turma é jovem, adulta ou idosa, conforme a média calculada.

'''t = int(input('Quantas pessoas há na turma? '))
turma = []
p1 = 0
p2 = 0 
p3 = 0
for c in range(1, t+1):
    p = int(input(f'Qual a idade do {c}° aluno? '))
    turma.append(p)
    if 0 <= p <= 25: p1 += 1
    elif 26 <= p <= 60: p2 += 1
    else: p3 += 1
media = float(sum(turma) / t)
print(f'A turma tem {t} alunos, onde {p1} aluno(s) tem entre 0 e 25 ano de idade.')
print(f'{p2} aluno(s) entre 26 e 60 anos de idade.')
print(f'E {p3} aluno(s) maiores de 60 anos de idade.')
print(f'A média de idade é de {media:.1f} anos.')
if 0 <= media <= 25: print('O que caracteriza uma turma Jovem.')
elif 26 <= media <= 60: print('O que caracteriza uma turma Adulta.')
else: print('O que caracteriza uma turma Idosa.')'''

#19. Numa eleição existem três candidatos. Faça um programa que peça o número total de eleitores. 
# Peça para cada eleitor votar e ao final mostrar o número de votos de cada candidato.

"""t = int(input('Quantos são os eleitores ao todo? '))
c1 = 0
c2 = 0
c3 = 0
c4 = 0
for c in range(1, t+1):
    print('''Escolha qual candidato votar:
          [1] Bolsonaro
          [2] Lula
          [3] Renan Santos
          [4] Nulo''')
    v = int(input('Qual o seu voto? '))
    if v == 1: c1 += 1
    elif v == 2: c2 += 1
    elif v == 3: c3 += 1
    else: c4 += 1
print(f'O candidato Bolsonaro recebeu {c1} voto(s) válidos.')
print(f'O candidato Lula recebeu {c2} voto(s) válidos.')
print(f'O candidato Renan Santos recebeu {c3} voto(s) válidos.')
print(f'Houve(ram) {c4} voto(s) nulos.')
print(f'Os votos totais foram de {c1+c2+c3+c4} votos.')"""

#20. Faça um programa que calcule o número médio de alunos por turma. 
# Para isto, peça a quantidade de turmas e a quantidade de alunos para cada turma. 
# As turmas não podem ter mais de 40 alunos.

'''t = int(input('Quantas são as turmas? '))
alunos = []
max = 40
for c in range(1, t+1):
    while True:
        a = int(input(f'Quantos alunos tem na {c}ª turma? '))
        if a <= max:
            break
        if a > max: print('Número de alunos por turma inválido. Tente novamente.')   
    alunos.append(a)
media = sum(alunos) / t
print(f'A média de alunos por turma é de {media:.1f} alunos.')'''

#21. O Sr. Manoel Joaquim possui uma grande loja de artigos de R$ 1,99, com cerca de 10 caixas. 
# Para agilizar o cálculo de quanto cada cliente deve pagar ele desenvolveu um tabela que 
# contém o número de itens que o cliente comprou e ao lado o valor da conta. 
# Desta forma a atendente do caixa precisa apenas contar quantos itens 
# o cliente está levando e olhar na tabela de preços. 
# Você foi contratado para desenvolver o programa que monta esta tabela de preços, 
# que conterá os preços de 1 até 50 produtos, 
# conforme o exemplo abaixo:
#Lojas Quase Dois - Tabela de preços
#1 - R$ 1.99
#2 - R$ 3.98
#...
#50 - R$ 99.50

'''p = int(input('Quantos são os produtos a serem comprados? '))
valor = 1.99
vt = p * valor
print(f'O valor total a ser pago pelos produtos é de R${vt:.2f}.')'''

'''valor = 1.99
for n in range(1, 51): 
    total = n * valor
    print(f'{n} produto(s) = R${total:.2f}.')'''

#22. O Sr. Manoel Joaquim expandiu seus negócios para além dos negócios de 1,99 e agora possui uma loja de 
# conveniências. Faça um programa que implemente uma caixa registradora rudimentar. 
# O programa deverá receber um número desconhecido de valores referentes aos preços das mercadorias. 
# Um valor zero deve ser informado pelo operador para indicar o final da compra. 
# O programa deve então mostrar o total da compra e perguntar o valor em dinheiro que o cliente forneceu, 
# para então calcular e mostrar o valor do troco. Após esta operação, o programa deverá voltar ao ponto inicial, 
# para registrar a próxima compra. A saída deve ser conforme o exemplo abaixo:
#Lojas Tabajara 
#Produto 1: R$ 2.20
#Produto 2: R$ 5.80
#Produto 3: R$ 0
#Total: R$ 9.00
#Dinheiro: R$ 20.00
#Troco: R$ 11.00
#...

'''print('{:=^20}'.format(' Lojas Manoel '))
print('Caixa Eletrônico')
a = 0
vt = []
while not a:
    valor = float(input('Qual o valor do produto? R$'))
    vt.append(valor)
    if valor == a:
        break
print('O valor total da compra foi de:')
print(sum(vt))
vr = float(input('Qual o valor recebido para pagamento? R$'))
troco = vr - sum(vt)
print(f'O seu troco é de: R${troco:.2f}.')'''

#23. Faça um programa que calcule o fatorial de um número inteiro fornecido pelo usuário. Ex.: 5!=5.4.3.2.1=120. 
# A saída deve ser conforme o exemplo abaixo:
#Fatorial de: 5
#5! =  5 . 4 . 3 . 2 . 1 = 120

'''def fatorial(n):
    resultado = 1
    i = 1
    while i <= n:
        resultado *= i
        i += 1
    return resultado

f = []
num = int(input('Qual número deseja saber o fatorial? '))
for x in range(1, num+1):
    f.append(x)
print(f'Fatorial de {num}:')
print(f'{num}! é: {'.'.join(map(str, f[::-1]))} = {fatorial(num)}')'''

#24. O Departamento Estadual de Meteorologia lhe contratou para desenvolver um programa que leia 
# um conjunto indeterminado de temperaturas, e informe ao final a menor e a maior temperaturas informadas, 
# bem como a média das temperaturas.

'''temp = []
a = 101
print('Meteorologia Estadual.')
while True:
    valor = float(input(f'Digite a temperatura registrada em °C (caso queira encerrar digite {a}): '))
    if valor == a: 
        break
    temp.append(valor)
    if len(temp) == 1: maior = menor = valor
    else:
        if valor > maior: maior = valor
        if valor < menor: menor = valor
if temp: 
    media = sum(temp) / len(temp)
    print(f'A maior temperatura registrada foi {maior}°C, e a menor foi {menor}°C.')
    print(f'A média de temperatura foi de {media:.1f}°C.')
else:
    print('Nenhuma temperatura informada.')'''

#25. Desenvolva um programa que faça a tabuada de um número qualquer inteiro que será digitado pelo usuário, 
# mas a tabuada não deve necessariamente iniciar em 1 e terminar em 10, 
# o valor inicial e final devem ser informados também pelo usuário, conforme exemplo abaixo:
#Montar a tabuada de: 5
#Começar por: 4
#Terminar em: 7
#Vou montar a tabuada de 5 começando em 4 e terminando em 7:
#5 X 4 = 20
#5 X 5 = 25
#5 X 6 = 30
#5 X 7 = 35
#Obs: Você deve verificar se o usuário não digitou o final menor que o inicial

'''n0 = int(input('Escolha a taboada que quer ver: '))
n1 = int(input('Qual operação deve começar a taboada? '))
n2 = int(input('Qual operação deve terminar a taboada? '))
if n2 < n1: 
        print('O fim não pode ser menor que o começo.')
for i in range(n1, n2 + 1):
    if n1 < n2: 
        print(f'{n0} x {i:1} = {n0 * i}')'''

#26. Uma academia deseja fazer um senso entre seus clientes para descobrir o mais alto, o mais baixo, 
# a mais gordo e o mais magro, para isto você deve fazer um programa que pergunte a cada um dos clientes da academia 
# seu código, sua altura e seu peso. O final da digitação de dados deve ser dada quando o usuário digitar 0 (zero) 
# no campo código. Ao encerrar o programa também deve ser informados os códigos e valores do clente mais alto, 
# do mais baixo, do mais gordo e do mais magro, além da média das alturas e dos pesos dos clientes.

'''print('{:=^40}'.format(' Senso Academia '))
alto = -1
baixo = 1e9
gordo = -1
magro = 1e9
code_alto = code_baixo = None
code_gordo = code_magro = None
soma_alt = 0.0
soma_peso = 0.0
qtde = 0
while True:
    code = int(input('Qual o seu código (Caso já tenha encerrado, digite 0)? '))
    if code == 0:
        break
    alt = float(input('Qual a sua altura? '))
    peso = float(input('Qual o seu peso? '))
    soma_alt += alt
    soma_peso += peso
    qtde += 1
    if alt > alto:
        alto = alt
        code_alto = code
    if alt < baixo:
        baixo = alt
        code_baixo = code
    if peso > gordo:
        gordo = peso
        code_gordo = code
    if peso < magro:
        magro = peso
        code_magro = code
if qtde == 0:
    print('Nenhum cliente foi cadastrado.')
else:
    media1 = soma_peso / qtde
    media2 = soma_alt / qtde
print(f'O código e o maior peso são: {code_gordo} - {gordo}Kg.')
print(f'O código e o menor peso são: {code_magro} - {magro}Kg.')
print(f'O código e a maior altura são: {code_alto} - {alto}m.')
print(f'O código e a menor altura são: {code_baixo} - {baixo}m.')
print(f'A média de peso é de: {media1:.1f}kg.')
print(f'A média de altura é de: {media2:.2f}m.')'''

#27. Um funcionário de uma empresa recebe aumento salarial anualmente: Sabe-se que:
#Esse funcionário foi contratado em 1995, com salário inicial de R$ 1.000,00;
#Em 1996 recebeu aumento de 1,5% sobre seu salário inicial;
#A partir de 1997 (inclusive), os aumentos salariais sempre correspondem ao dobro do percentual do ano anterior. 
#Faça um programa que determine o salário atual desse funcionário. Após concluir isto, 
#altere o programa permitindo que o usuário digite o salário inicial do funcionário.

'''from datetime import date
ano_atual = date.today().year
ano1 = 1996
taxa = 0.015
s = float(input('Qual o seu salário quando começou? '))
print(f'Seu salário em 1995 era de R${s:.3f}.')
for ano in range(ano1, ano_atual + 1):
    s = s * (1 + taxa)
    taxa = taxa * 2
    print(f'No ano {ano}, você recebeu um aumento de {taxa*100:.2f}%.')
    print(f'Seu salário ficou em {s:.3f} reais.')'''

#28. Faça um programa que leia dez conjuntos de dois valores, o primeiro representando o número do aluno 
# e o segundo representando a sua altura em centímetros. Encontre o aluno mais alto e o mais baixo. 
# Mostre o número do aluno mais alto e o número do aluno mais baixo, junto com suas alturas.

'''maior_alt = -1
menor_alt = 1e9
num_maior = None 
num_menor = None
for x in range(1, 11):
    num = int(input('Qual o seu número? '))
    alt = float(input('Qual a sua altura? '))
    if x == 1:
        num_maior = num_menor = num
        maior_alt = menor_alt = alt
    if alt > maior_alt:
        num_maior = num
        maior_alt = alt
    if alt < menor_alt:
        num_menor = num
        menor_alt = alt
print('De acordo com a lista fornecida temos:')
print(f'O aluno com a maior altura é o de número {num_maior}, com {maior_alt}m.')
print(f'O aluno com a menor altura é o de número {num_menor}, com {menor_alt}m.')'''

#29. Foi feita uma estatística em cinco cidades brasileiras para coletar dados sobre acidentes de trânsito. 
# Foram obtidos os seguintes dados:
#Código da cidade;
#Número de veículos de passeio (em 1999);
#Número de acidentes de trânsito com vítimas (em 1999). 
#Deseja-se saber:
#Qual o maior e menor índice de acidentes de transito e a que cidade pertence;
#Qual a média de veículos nas cinco cidades juntas;
#Qual a média de acidentes de trânsito nas cidades com menos de 2.000 veículos de passeio.

"""maior_indice = None
menor_indice = None
code_maior = None
code_menor = None
veic = []
menos_veic_acid = []
qtde_menos = []
for x in range(1, 6):
    code = int(input('Qual o código da cidade? '))
    nv = int(input('Qual o número de veículos? '))
    na = int(input('Qual o número de acidenteas com vítimas? '))
    if x == 1:
        maior_indice = menor_indice = na
        code_maior = code_menor = code
    if na > maior_indice:
        maior_indice = na
        code_maior = code
    if na < menor_indice:
        menor_indice = na
        code_menor = code
    veic.append(nv)
    if nv < 2000:
            qtde_menos.append(code)
            menos_veic_acid.append(na)

print(f'O maior índice de acientes foi de {maior_indice} acidentes, na cidade {code_maior}.')
print(f'O menor índice de acidentes foi de {menor_indice} acidentes, na cidade {code_menor}.')
mediaveic = sum(veic) / len(veic)
print(f'A média de veículos das cidades é de {mediaveic:.1f} carros.')
if len(qtde_menos) == 0:
        print('Nenhuma cidade tem menos de 2000 veículos de passeio.')
else:
    print(f'''Além disso, as cidades {', '.join(map(str, qtde_menos))}, com menos de 2000 veículos de passeio,
tiveram os índices de acidentes, respecitivamente {', '.join(map(str, menos_veic_acid))} acidentes.''')
    print(f'Dando uma média de {(sum(menos_veic_acid) / len(menos_veic_acid)):.1f} acidentes.')"""

#30. Faça um programa que receba o valor de uma dívida e mostre uma tabela com os seguintes dados: 
# valor da dívida, valor dos juros, quantidade de parcelas e valor da parcela.
#Os juros e a quantidade de parcelas seguem a tabela abaixo:
#Quantidade de Parcelas  % de Juros sobre o valor inicial da dívida
#1       0
#3       10
#6       15
#9       20
#12      25
#Exemplo de saída do programa:
#Valor da Dívida Valor dos Juros Quantidade de Parcelas  Valor da Parcela
#R$ 1.000,00     0               1                       R$  1.000,00
#R$ 1.100,00     100             3                       R$    366,00
#R$ 1.150,00     150             6                       R$    191,67

'''p3 = 0.1
p6 = 0.15
p9 = 0.2
p12 = 0.25
valor = float(input('Qual o valor inical da dívida? R$'))
print(f'{'Valor da Dívida':<18}  {'Juros':<10}   {'Qtde. de Parc.':<14}   {'Parcelas':<18}')
print(f'R${valor:.2f}   0       1                R${valor:.2f}')
print(f'R${((valor * p3) + valor):.2f}   {valor * p3:>8,.2f}       3               R${(((valor * p3) + valor) / 3):.2f}')
print(f'R${((valor * p6) + valor):.2f}   {valor * p6:>8,.2f}       6               R${(((valor * p6) + valor) / 6):.2f}')
print(f'R${((valor * p9) + valor):.2f}   {valor * p9:>8,.2f}       9               R${(((valor * p9) + valor) / 9):.2f}')
print(f'R${((valor * p12) + valor):.2f}   {valor * p12:>8,.2f}       12               R${(((valor * p12) + valor) / 12):.2f}')'''

'''parcelas = [1, 3, 6, 9, 12]
taxas = [0, 0.10, 0.15, 0.20, 0.25]
valor = float(input('Qual o valor inicial da dívida? R$'))
print(f'{"Valor da Dívida":>18} {"Juros":>10} {"Qtde. Parc.":>12} {"Valor da Parcela":>18}')
print('-' * 62)
for p, t in zip(parcelas, taxas):
    divida = valor * (1 + t)
    juros = valor * t
    valor_parcela = divida / p
    print(f'R${divida:>15,.2f} {juros:>10,.2f} {p:>11} R${valor_parcela:>15,.2f}')'''

#31. Faça um programa que leia uma quantidade indeterminada de números positivos e conte quantos deles 
# estão nos seguintes intervalos: [0-25], [26-50], [51-75] e [76-100]. 
# A entrada de dados deverá terminar quando for lido um número negativo.

'''def unico(seq, value):
    if value not in seq:
        seq.append(value)

n125 = []
n2650 = []
n5175 = []
n76100 = []
while True:
    try:
        num = int(input('Digite um número entre 1 e 100 (-1 para encerrar): '))
        if 1 <= num <= 100:
            if 1 <= num <= 25:
                unico(n125, num)
            elif 26 <= num <= 50:
                unico(n2650, num)
            elif 51 <= num <= 75:
                unico(n5175, num)
            else:
                unico(n76100, num)
            continue
        if num == 0 or num > 100:
            print('0 e valores acima de 100 não são válidos nessas demostração.')
            continue
        if num == -1:
            break
    except ValueError:
        print('Digite números válidos.')
print(f'Há {len(n125)} número(s) ({', '.join(map(str, n125))}) entre 1 e 25.')
print(f'Há {len(n2650)} número(s) ({', '.join(map(str, n2650))}) entre 26 e 50.')
print(f'Há {len(n5175)} núemro(s) ({', '.join(map(str, n5175))}) entre 51 e 75.')
print(f'Há {len(n76100)} número(s) ({', '.join(map(str, n76100))}) entre 76 e 100.')'''

#32. O cardápio de uma lanchonete é o seguinte:
#Especificação   Código  Preço
#Cachorro Quente 100     R$ 1,20
#Bauru Simples   101     R$ 1,30
#Bauru com ovo   102     R$ 1,50
#Hambúrguer      103     R$ 1,20
#Cheeseburguer   104     R$ 1,30
#Refrigerante    105     R$ 1,00
#Faça um programa que leia o código dos itens pedidos e as quantidades desejadas. 
#Calcule e mostre o valor a ser pago por item (preço * quantidade) e o total geral do pedido. 
#Considere que o cliente deve informar quando o pedido deve ser encerrado

"""pvalor = []
qtdvalor = []
print('{:=^50}'.format(' Lanchonete Morte Lenta!!! '))
while True:
    while True:
        try:
            pedido = int(input('''Qual o seu pedido (digite o código)?
            Opções:          Código:  Preço:
            Cachorro Quente   100     R$ 1,20
            Bauru Simples     101     R$ 1,30
            Bauru com ovo     102     R$ 1,50
            Hambúrguer        103     R$ 1,20
            Cheeseburguer     104     R$ 1,30
            Refrigerante      105     R$ 1,00
            Código do produto: '''))
            if pedido < 100 or pedido > 105:
                print('Código não identificado.')
                continue
            if pedido == 100:
                pedido = 1.20
                pvalor.append(pedido)
            elif pedido == 101:
                pedido = 1.30
                pvalor.append(pedido)
            elif pedido == 102:
                pedido = 1.50
                pvalor.append(pedido)
            elif pedido == 103:
                pedido = 1.20
                pvalor.append(pedido)
            elif pedido == 104:
                pedido = 1.30
                pvalor.append(pedido)
            else:
                pedido = 1.00
                pvalor.append(pedido)
            break
        except ValueError:
            print('Código não identificado.')
    while True:
        try:
            qtd = int(input('Digite se você quer 1 ou mais unidades do produto: '))
            if qtd <= 0:
                print('Quantidade não identificada.')
                continue
            elif qtd > 0:
                qtdvalor.append(qtd)
                break
        except ValueError:
            print('Quantidade não identificada.')
    while True:
        r = str(input('Deseja pedir mais alguma coisa? [S/N] ')).strip()
        if len(r) > 0:
            r = r[0]
            if r in 'SsNn' and len(r) == 1:
                break
            print('Opção inválida.')
    if r in 'Nn':
        print('Pedido encerrado.')
        break
ptotal = list(zip(pvalor, qtdvalor))
print('{:=^50}'.format(' Nota Fiscal '))
total = 0
for preco, quant in ptotal:
    subtotal = preco * quant
    total += subtotal
    print(f'R${preco:.2f} x {quant} = R${subtotal:.2f}')
print('=' * 50)
print(f'O valor total a pagar é de: R${total:.2f}.')
#total = sum(preco * quant for preco, quant in ptotal)
#print(f'Total a pagar: R${total:.2f}.')"""

# Dicionários para dados
"""cardapio = {
    100: ('Cachorro Quente', 1.20),
    101: ('Bauru Simples', 1.30),
    102: ('Bauru com ovo', 1.50),
    103: ('Hambúrguer', 1.20),
    104: ('Cheeseburguer', 1.30),
    105: ('Refrigerante', 1.00)
}

pedidos = []  # Lista de (nome, preco, quantidade)

print('{:=^50}'.format(' Lanchonete Morte Lenta!!! '))

while True:
    # Validação do código
    while True:
        try:
            print('''Qual o seu pedido (digite o código)?
Opções:          Código:  Preço:
Cachorro Quente   100     R$ 1,20
Bauru Simples     101     R$ 1,30
Bauru com ovo     102     R$ 1,50
Hambúrguer        103     R$ 1,20
Cheeseburguer     104     R$ 1,30
Refrigerante      105     R$ 1,00''')
            cod = int(input('Código do produto: '))
            if cod in cardapio:  # ← Verifica se existe no dicionário
                nome, preco = cardapio[cod]  # ← Desempacota nome e preço
                break
            print('Código não identificado.')
        except ValueError:
            print('Código não identificado.')
    # Validação da quantidade
    while True:
        try:
            qtd = int(input('Digite se você quer 1 ou mais unidades: '))
            if qtd > 0:
                pedidos.append((nome, preco, qtd))  # ← Guarda tudo junto
                break
            print('Quantidade não identificada.')
        except ValueError:
            print('Quantidade não identificada.')
    # Continuar?
    while True:
        r = input('Deseja mais alguma coisa? [S/N] ').strip()
        if len(r) > 0:
            r = r[0]
            if r in 'SsNn' and len(r) == 1:
                break
            print('Opção inválida.')
    if r in 'Nn':
        print('Pedido encerrado.')
        break
# Nota Fiscal
print('\n{:=^50}'.format(' NOTA FISCAL '))
total = 0
for nome, preco, qtd in pedidos:
    subtotal = preco * qtd
    total += subtotal
    print(f'{nome:<15} R${preco:.2f} x {qtd} = R${subtotal:.2f}')
print('=' * 50)
print(f'TOTAL: R${total:.2f}')"""

#33. Em uma eleição presidencial existem quatro candidatos. Os votos são informados por meio de código. 
# Os códigos utilizados são:
#1 , 2, 3, 4  - Votos para os respectivos candidatos 
#(você deve montar a tabela ex: 1 - Jose/ 2- João/etc)
#5 - Voto Nulo
#6 - Voto em Branco
#Faça um programa que calcule e mostre:
#O total de votos para cada candidato;
#O total de votos nulos;
#O total de votos em branco;
#A percentagem de votos nulos sobre o total de votos;
#A percentagem de votos em branco sobre o total de votos. Para finalizar o conjunto de votos tem-se o valor zero.

"""c1 = c2 = c3 = c4 = nulo = branco = total = 0
while True:
    while True:
        try:
            print('''Escolha qual a opção de voto (0 para encerrar):
                [1] Candidato 1
                [2] Candidato 2
                [3] Candidato 3
                [4] Candidato 4
                [5] Nulo
                [6] Branco''')
            v = int(input('Qual o seu voto? '))
            if v == 0:
                break
            elif v == 1: c1 += 1; total += 1
            elif v == 2: c2 += 1; total += 1
            elif v == 3: c3 += 1; total += 1
            elif v == 4: c4 += 1; total += 1
            elif v == 5: nulo += 1; total += 1
            elif v == 6: branco += 1; total += 1
            else: print('Voto Inválido.')
        except ValueError:
            print('Voto Inválido.')
    break
print(f'Houveram {total} voto(s) ao todo.')
print(f'O candidato 1 teve {c1} voto(s).')
print(f'O candidato 2 teve {c2} voto(s).')
print(f'O candidato 3 teve {c3} voto(s).')
print(f'O candidato 4 teve {c4} voto(s).')
print(f'Houveram {nulo} voto(s) nulos, que representam {nulo / total:.2f}% do total de {total} voto(s).')
print(f'E houveram {branco} voto(s) em branco, que representam {branco / total:.2f}% do total de {total} voto(s).')"""

#34. Desenvolver um programa para verificar a nota do aluno em uma prova com 10 questões, 
# o programa deve perguntar ao aluno a resposta de cada questão e ao final comparar com o gabarito da prova 
# e assim calcular o total de acertos e a nota (atribuir 1 ponto por resposta certa). 
# Após cada aluno utilizar o sistema deve ser feita uma pergunta se outro aluno vai utilizar o sistema. 
# Após todos os alunos terem respondido informar:
#Maior e Menor Acerto;
#Total de Alunos que utilizaram o sistema;
#A Média das Notas da Turma.
#Gabarito da Prova:

#01 - A
#02 - B
#03 - C
#04 - D
#05 - E
#06 - E
#07 - D
#08 - C
#09 - B
#10 - A
#Após concluir isto você poderia incrementar o programa permitindo que o professor digite o gabarito da prova 
#antes dos alunos usarem o programa.

'''gabarito = {1: 'A',
2: 'B',
3: 'C',
4: 'D',
5: 'E',
6: 'E',
7: 'D',
8: 'C',
9: 'B',
10: 'A'
}
totaluno = 0
notas = []
print('Correção da prova de Física Moderna.')
while True:
    correção = []
    for x in range(1, 11):
        while True:
            r = str(input(f'Digite a sua resposta para a {x}ª questão: ')).strip().upper()
            if len(r) == 1 and r[0] in 'ABCDE':
                break
            else:
                print('Resposta inválida. Use A, B, C, D ou E.') 
        if r == gabarito[x]:
            correção.append((x, r, 'Acertou'))
        else:
            correção.append((x, r, 'Errou'))
    print('=' * 30)
    print('Resultado:')
    for quest, resp, status in correção:
        print(f'{quest}ª: {resp} - {status} (Gabarito: {gabarito[quest]})')
    nota = sum(1 for q, r, s in correção if s == 'Acertou')
    notas.append(nota)
    totaluno += 1
    print(f'Sua nota é {nota:.1f}')
    print('=' * 30)
    while True:
        novo = str(input('Outro aluno deseja fazer a correção? [S/N] ')).strip().upper()
        if len(novo) > 0 and novo[0] in 'SN':
            break
        else:
            print('Condição Inválida.')
    if novo == 'N':
        break
print('=' * 30)
print('Correção Encerrada.')
print('=' * 30)
if len(notas) > 0:
    print(f'A maior nota da turma foi {max(notas):.1f}.')
    print(f'A menor nota da turma foi {min(notas):.1f}.')
    print(f'A turma tem {totaluno} alunos e a média da turma foi de {sum(notas) / len(notas):.1f}.')
else:
    print('Nenhum aluno fez a prova.')'''

#35. Em uma competição de salto em distância cada atleta tem direito a cinco saltos. 
# No final da série de saltos de cada atleta, o melhor e o pior resultados são eliminados. 
# O seu resultado fica sendo a média dos três valores restantes. Você deve fazer um programa que receba 
# o nome e as cinco distâncias alcançadas pelo atleta em seus saltos e depois informe a média dos saltos 
# conforme a descrição acima informada (retirar o melhor e o pior salto e depois calcular a média). 
# Faça uso de uma lista para armazenar os saltos. Os saltos são informados na ordem da execução, 
# portanto não são ordenados. O programa deve ser encerrado quando não for informado o nome do atleta. 
# A saída do programa deve ser conforme o exemplo abaixo:
#Atleta: Rodrigo Curvêllo

#Primeiro Salto: 6.5 m
#Segundo Salto: 6.1 m
#Terceiro Salto: 6.2 m
#Quarto Salto: 5.4 m
#Quinto Salto: 5.3 m

#Melhor salto:  6.5 m
#Pior salto: 5.3 m
#Média dos demais saltos: 5.9 m

#Resultado final:
#Rodrigo Curvêllo: 5.9 m

"""saltos = []
while True:
    while True:
        nome = str(input('Nome do atleta: ')).strip().title()
        if nome == '':
            print('Erro! Tente Novamente.')
        elif any(caractere.isdigit() for caractere in nome):
            print('Erro! Tente Novamente.')
        else:
            break
    print('Atleta Cadastrado.')
    for x in range(1, 6):
        while True:
            try:
                salto = float(input(f'Qual foi a altura do {x}º salto? '))
                if salto >= 0:
                    saltos.append(salto)
                    print('Salto cadastrado.')
                    break
                print('Medição Inválida.')
            except ValueError:
                print('Medição Inválida.')
    break
media = ((sum(saltos) - max(saltos)) - min(saltos)) / 3
resultado = media
print('=' * 30)
print(f'Atleta: {nome}')
print(f'''Primeiro Salto: {saltos[0]}m
Segundo Salto: {saltos[1]}m
Terceiro Salto: {saltos[2]}m
Quarto Salto: {saltos[3]}m
Quinto Salto: {saltos[4]}m
''')
print(f'''Melhor Salto: {max(saltos)}m
Pior Salto: {min(saltos)}m
Média dos demais saltos: {media:.1f}m
''')
print(f'Resultado Final:\n{nome}: {resultado:.1f}m')"""

#36. Em uma competição de ginástica, cada atleta recebe votos de sete jurados. 
# A melhor e a pior nota são eliminadas. A sua nota fica sendo a média dos votos restantes. 
# Você deve fazer um programa que receba o nome do ginasta e as notas dos sete jurados alcançadas pelo atleta 
# em sua apresentação e depois informe a sua média, conforme a descrição acima informada 
# (retirar o melhor e o pior salto e depois calcular a média com as notas restantes). 
# As notas não são informados ordenadas. Um exemplo de saída do programa deve ser conforme o exemplo abaixo:
#Atleta: Aparecido Parente
#Nota: 9.9
#Nota: 7.5
#Nota: 9.5
#Nota: 8.5
#Nota: 9.0
#Nota: 8.5
#Nota: 9.7

#Resultado final:
#Atleta: Aparecido Parente
#Melhor nota: 9.9
#Pior nota: 7.5
#Média: 9,04

"""notas = []
while True:
    while True:
        nome = str(input('Nome do atleta: ')).strip().title()
        if nome == '':
            print('Erro! Tente Novamente.')
        elif any(caractere.isdigit() for caractere in nome):
            print('Erro! Tente Novamente.')
        else:
            break
    print('Atleta Cadastrado.')
    for x in range(1, 8):
        while True:
            try:
                nota = float(input(f'Qual foi a nota do {x}º jurado? '))
                if nota >= 0:
                    notas.append(nota)
                    print('Nota cadastrada.')
                    break
                print('Erro! Tente Novamente.')
            except ValueError:
                print('Erro! Tente Novamente.')
    break
media = ((sum(notas) - max(notas)) - min(notas)) / 5
resultado = media
print('=' * 30)
print(f'Atleta: {nome}')
print(f'''Nota do Primeiro Jurado: {notas[0]}
Nota do Segundo Jurado: {notas[1]}
Nota do Terceiro Jurado: {notas[2]}
Nota do Quarto Jurado: {notas[3]}
Nota do Quinto Jurado: {notas[4]}
Nota do Sexto Jurado: {notas[5]}
Nota do Sétimo Jurado: {notas[6]}
''')
print(f'''Melhor Nota: {max(notas)}
Pior Nota: {min(notas)}
Média das demais notas: {media:.2f}
''')
print(f'Resultado Final:\n{nome}: Nota {resultado:.2f}')"""

#37. Faça um programa que peça um numero inteiro positivo e em seguida mostre este numero invertido.
#Exemplo:
#  12376489
#  => 98467321

'''while True:
    while True:
        inverso = None
        try:
            num = str(input('Digite um número com pelo menos 2 algarismo quaisquer: '))
            if len(num) >= 2:
                inverso = num[::-1]
                break
            print('Precisa ter pelo menos 2 algarismos.')
        except ValueError:
            print('Precisa ter pelo menos 2 algarismos.')
    print(f'Inverso de {num} é {inverso}')
    while True:
        r = str(input('Quer testar outro número? [S/N] ')).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            break
        else:
            print('Erro! Tente Novamente.')
    if r == 'N':
        break'''

#38. Faça um programa que mostre os n termos da Série a seguir:
#  S = 1/1 + 2/3 + 3/5 + 4/7 + 5/9 + ... + n/m. 
#Imprima no final a soma da série.

'''while True:
    soma = 0
    while True:
        try:
            n = int(input('Quantos termos da série você deseja calcular? '))
            if n <= 0:
                print('Digite um número maior que 0.')
            else:
                break
        except ValueError:
            print('Digite um número maior que 0.')
    print('=' * 20)
    print('Série calculada:')
    for i in range(1, n + 1):
        numerador = i
        denominador = 2 * i - 1
        termo = numerador / denominador
        soma += termo
        if i == n:
            print(f'{numerador}/{denominador}', end='')
        else:
            print(f'{numerador}/{denominador} + ', end='')
    print(f'\nSoma da série = {soma:.4f}')
    print('=' * 20)
    while True:
        r = str(input('Deseja saber mais termo e sua soma? [S/N] ')).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            break
        else: print('Erro! Tente Novamente.')
    if r == 'N':
        break'''

#39. Sendo H= 1 + 1/2 + 1/3 + 1/4 + ... + 1/N, Faça um programa que calcule o valor de H com N termos.

'''while True:
    soma = 0
    while True:
        try:
            n = int(input('Quantos termos da série você deseja calcular? '))
            if n <= 0:
                print('Digite um número maior que 0.')
            else:
                break
        except ValueError:
            print('Digite um número maior que 0.')
    print('=' * 40)
    print('Série calculada:')
    for i in range(1, n + 1):
        num = 1
        den = i
        termo = num / den
        soma += termo
        if i == n:
                print(f'{num}/{den}', end='')
        else:
            print(f'{num}/{den} + ', end='')
    print(f'\nSoma da série = {soma:.4f}')
    print('=' * 40)
    while True:
        r = str(input('Deseja saber mais termo e sua soma? [S/N] ')).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            break
        else: print('Erro! Tente Novamente.')
    if r == 'N':
        break'''

#tuplas, listas e dicionários

#40. Faça um Programa que leia um vetor de 5 números inteiros e mostre-os.
'''números = []
for x in range(1, 6):
    while True:
        try:
            n = int(input('Digite um número: '))
            if n < 0:
                print('Número negativo não é permitido.')
            else:
                números.append(n)
                break
        except ValueError:
            print('Operação Inválida.')
print(números)'''

#41. Faça um Programa que leia um vetor de 10 números reais e mostre-os na ordem inversa.
'''números = []
while True:
    for x in range(1, 11):
        try:
            n = float(input('Digite um número: '))
            números.append(n)
        except ValueError:
            print('Operação Inválida.')
    break
números.reverse()
print(números)'''

#42. Faça um Programa que leia 4 notas, mostre as notas e a média na tela
'''notas = []
for x in range(1, 5):
    while True:
        try:
            nota = float(input(f'Digite a {x}ª nota: '))
            if nota < 0:
                print('Nota Inválida.')
            else:
                notas.append(nota)
                break
        except ValueError:
            print('Operação Inválida.')
média = sum(notas) / len(notas)
print(f'As notas foram: {', '.join(map(str, notas))}')
print(f'E a média foi: {média:.1f}')'''

#43. Faça um Programa que leia um vetor de 10 caracteres, e diga quantas consoantes foram lidas. Imprima as consoantes
'''letras = []
for x in range(1, 11):
    while True:
        letra = str(input('Digite uma letra: ')).strip().upper()[0]
        if letra == '':
            print('Letra não cadastrada.')
        else:
            letras.append(letra)
            break
print('A consoantes escritas foram:')
for l in letras:
    if l not in 'AEIOU':
        print(f'{l}', end=', ')'''

#44. Faça um Programa que leia 20 números inteiros e armazene-os num vetor. 
# Armazene os números pares no vetor PAR e os números IMPARES no vetor impar. Imprima os três vetores
'''números = []
par = []
ímpar = []
for x in range(1, 21):
    while True:
        try:
            n = int(input(f'Digite o {x}º número: '))
            if n < 0:
                print('Números negativos não permitidos.')
            else:
                if n % 2 == 0 and n not in números:
                    números.append(n)
                    par.append(n)
                    break
                elif n % 2 == 1 and n not in números:
                    números.append(n)
                    ímpar.append(n)
                    break
        except ValueError:
            print('Operação Inválida.')
print(f'O números totais são: {', '.join(map(str, números))}.')
print(f'Os números pares são: {', '.join(map(str, par))}.')
print(f'Os números ímpares são: {', '.join(map(str, ímpar))}.')'''

#45. Faça um Programa que peça as quatro notas de 10 alunos, 
# calcule e armazene num vetor a média de cada aluno, imprima o número de alunos com média maior ou igual a 7.0.
'''notas = []
médias = []
for x in range(1, 3):
    nota = []
    nota.clear()
    for c in range(1, 4):
        while True:
            try:
                n = float(input(f'{x}º aluno: Nota {c}: '))
                if n < 0:
                    print('Nota Inválida.')
                else:
                    print('Nota Cadastrada.')
                    nota.append(n)
                    break
            except ValueError:
                print('Operação Inválida.')
    notas.append(nota[:])
    média = sum(nota) / len(nota)
    médias.append(média)
#for i, v in enumerate(notas):
#    print(f'As notas do {i + 1}º aluno foram: {", ".join(map(str, v))}.')
#    print(f'Sua média foi de: {médias[i]:.1f}')
for i, (v, m) in enumerate(zip(notas, médias)):
    print(f'As notas do {i + 1}º aluno foram: {", ".join(map(str, v))}.')
    print(f'Sua média foi de: {m:.1f}')'''

#46. Faça um Programa que leia um vetor de 5 números inteiros, mostre a soma, a multiplicação e os números.
'''números = []
vezes = 1
for x in range(1, 6):
    while True:
        try:
            n = int(input(f'Digite o {x}º número (0 não é válido): '))
            if n <= 0:
                print('Número Inválido.')
            else:
                números.append(n)
                vezes *= n
                break
        except ValueError:
            print('Operação Inválida.')
print(f'Os números digitados foram: {', '.join(map(str, números))}')
print(f'A soma dos números é: {sum(números)}')
print(f'O resultado da multiplicação dos números é: {vezes}')'''

#47. Faça um Programa que peça a idade e a altura de 5 pessoas, armazene cada informação no seu respectivo vetor. 
# Imprima a idade e a altura na ordem inversa a ordem lida.
'''idades = []
alturas = []
for x in range(1, 6):
    while True:
        try:
            idade = int(input('Digite a idade: '))
            if idade <= 0 or idade > 120:
                print('Idade fora do esopo do programa.')
            else:
                idades.append(idade)
                break
        except ValueError:
            print('Operação Inválida.')
    while True:
        try:
            altura = float(input('Digite a altura: '))
            if altura <= 1.0 or altura > 2.5:
                print('Altura fora do escopo do programa.')
            else:
                alturas.append(altura)
                break
        except ValueError:
            print('Operação Inválida.')

combinadas = list(zip(idades, alturas))
combinadas.reverse()
print(combinadas)'''

#48. Faça um Programa que leia um vetor A com 10 números inteiros, calcule e mostre a soma dos quadrados dos elementos do vetor.
'''num = []
for x in range(1, 11):
    while True:
        try:
            n = int(input(f'Digite o {x}º número: '))
            if n <= 0:
                print('0 ou números negativos são inválidos.')
            else:
                num.append(n)
                break
        except ValueError:
            print('Operação Inválida.')
somaquad = 0
for c in range(len(num) + 1):
    somaquad += c ** 2
print(somaquad)'''

#49. Faça um Programa que leia dois vetores com 10 elementos cada. 
# Gere um terceiro vetor de 20 elementos, cujos valores deverão ser compostos pelos elementos intercalados dos dois outros vetores.
'''pares = []
ímpares = []
for x in range(1, 21):
    while True:
        try:
            num = int(input(f'Digite o {x}º número: '))
            if num < 0:
                print('Número negativo é inválido.')
            else:
                if num % 2 == 0 and len(pares) < 10 and num not in pares:
                    print('Número adicionado aos pares.')
                    pares.append(num)
                    break
                elif num % 2 == 1 and len(ímpares) < 10 and num not in ímpares:
                    print('Número adicionado aos ímpares.')
                    ímpares.append(num)
                    break
                else:
                    if len(pares) == 10:
                        print('Lista de pares completa.')
                    elif len(ímpares) == 10:
                        print('Lista de ímpares completa.')
        except ValueError:
            print('Operação Inválida.')
números = []
números = pares + ímpares
números.sort()
print(números)'''

#50. Foram anotadas as idades e alturas de 30 alunos. 
# Faça um Programa que determine quantos alunos com mais de 13 anos possuem altura inferior à média de altura desses alunos.
'''aluno = {}
alunos = []
for x in range(1, 31):
    aluno.clear()
    while True:
        try:
            aluno['Idade'] = int(input(f'Digite a idade do {x}º aluno: '))
            if aluno['Idade'] <= 0 or aluno['Idade'] > 120:
                print('Idade fora do escopo do programa.')
            else:
                print('Idade Cadastrada.')
                break
        except ValueError:
            print('Operação Inválida.')
    while True:
        try:
            aluno['Altura'] = float(input(f'Digite a altura do {x}º aluno: '))
            if aluno['Altura'] <= 1.0 or aluno['Altura'] > 2.5:
                print('Altura fora do escopo do programa.')
            else:
                print('Altura Cadatrada.')
                break
        except ValueError:
            print('Operação Inválida.')
    alunos.append(aluno.copy())
altura_alunos = []
for i, v in enumerate(alunos):
    altura_alunos.append(v['Altura'])
média = sum(altura_alunos) / len(altura_alunos)
alunos_menores = 0
for i, v in enumerate(alunos):
    if v['Altura'] < média and v['Idade'] > 13:
        alunos_menores += 1
print(f'A média de altura dos alunos é de: {média:.2f}m.')
print(f'Há um total de {alunos_menores} aluno(s) com mais de 13 anos e menores que a média de altura.')'''

#51. Faça um programa que receba a temperatura média de cada mês do ano e armazene-as em uma lista. 
# Após isto, calcule a média anual das temperaturas e mostre todas as temperaturas acima da média anual, 
# e em que mês elas ocorreram (mostrar o mês por extenso: 1 – Janeiro, 2 – Fevereiro, . . . ).
'''mês = {}
ano = []
for x in range(1, 13):
    mês.clear()
    while True:
        try:
            mês['Mês'] = float(input(f'Digite a temperatura(°C) média registrada do {x}º mês: '))
            if x == 1:
                mês['Janeiro'] = mês.pop('Mês')
                break
            elif x == 2:
                mês['Fevereiro'] = mês.pop('Mês')
                break
            elif x == 3:
                mês['Março'] = mês.pop('Mês')
                break
            elif x == 4:
                mês['Abril'] = mês.pop('Mês')
                break
            elif x == 5:
                mês['Maio'] = mês.pop('Mês')
                break
            elif x == 6:
                mês['Junho'] = mês.pop('Mês')
                break
            elif x == 7:
                mês['Julho'] = mês.pop('Mês')
                break
            elif x == 8:
                mês['Agosto'] = mês.pop('Mês')
                break
            elif x == 9:
                mês['Setembro'] = mês.pop('Mês')
                break
            elif x == 10:
                mês['Outubro'] = mês.pop('Mês')
                break
            elif x == 11:
                mês['Novembro'] = mês.pop('Mês')
                break
            elif x == 12:
                mês['Dezembro'] = mês.pop('Mês')
                break
        except ValueError:
            print('Operação Inválida.')
    ano.append(mês.copy())
temperaturas = []
for i, v in enumerate(ano):
    for d in v.values():
        temperaturas.append(d)
média_anual = sum(temperaturas) / len(temperaturas)
print(f'A média anual foi de: {média_anual:.1f}ºC.')
print(f'Os mêses com temperatura média acima da média anual foram:')
for i, v in enumerate(ano):
    for k, j in v.items():
        if j > média_anual:
            print(f'{k}: {j}ºC')'''

#52. Utilizando listas faça um programa que faça 5 perguntas para uma pessoa sobre um crime. As perguntas são:
#"Telefonou para a vítima?"
#"Esteve no local do crime?"
#"Mora perto da vítima?"
#"Devia para a vítima?"
#"Já trabalhou com a vítima?"
#O programa deve no final emitir uma classificação sobre a participação da pessoa no crime. 
#Se a pessoa responder positivamente a 2 questões ela deve ser classificada como "Suspeita", entre 3 e 4 como "Cúmplice" e 5 como "Assassino". 
#Caso contrário, ele será classificado como "Inocente".
'''perguntas = {}
suspeitos = []
for s in range(1, 6):
    print(f'Interrogatótio: Pessoa {s}.')
    while True:
        while True:
            perguntas['P1'] = str(input('Telefonou para a vítima? [S/N] ')).strip().title()
            if perguntas['P1'] == '' or perguntas['P1'][0] not in 'SN':
                print('Resposta não computada.')
            else:
                if perguntas['P1'] == 'S':
                    perguntas['P1'] = 'Sim'
                    print('Resposta computada.')
                    break
                elif perguntas['P1'] == 'N':
                    perguntas['P1'] = 'Não'
                    print('Resposta computada.')
                    break
        while True:
            perguntas['P2'] = str(input('Esteve no local do crime? [S/N] ')).strip().title()
            if perguntas['P2'] == '' or perguntas['P2'][0] not in 'SN':
                print('Resposta não computada.')
            else:
                if perguntas['P2'] == 'S':
                    perguntas['P2'] = 'Sim'
                    print('Resposta computada.')
                    break
                elif perguntas['P2'] == 'N':
                    perguntas['P2'] = 'Não'
                    print('Resposta computada.')
                    break
        while True:
            perguntas['P3'] = str(input('Mora perto da vítima? [S/N] ')).strip().title()
            if perguntas['P3'] == '' or perguntas['P3'][0] not in 'SN':
                print('Resposta não computada.')
            else:
                if perguntas['P3'] == 'S':
                    perguntas['P3'] = 'Sim'
                    print('Resposta computada.')
                    break
                elif perguntas['P3'] == 'N':
                    perguntas['P3'] = 'Não'
                    print('Resposta computada.')
                    break
        while True:
            perguntas['P4'] = str(input('Devia para a vítima? [S/N] ')).strip().title()
            if perguntas['P4'] == '' or perguntas['P4'][0] not in 'SN':
                print('Resposta não computada.')
            else:
                if perguntas['P4'] == 'S':
                    perguntas['P4'] = 'Sim'
                    print('Resposta computada.')
                    break
                elif perguntas['P4'] == 'N':
                    perguntas['P4'] = 'Não'
                    print('Resposta computada.')
                    break
        while True:
            perguntas['P5'] = str(input('Já trabalhou com a vítima? [S/N] ')).strip().title()
            if perguntas['P5'] == '' or perguntas['P5'][0] not in 'SN':
                print('Resposta não computada.')
            else:
                if perguntas['P5'] == 'S':
                    perguntas['P5'] = 'Sim'
                    print('Resposta computada.')
                    break
                elif perguntas['P5'] == 'N':
                    perguntas['P5'] = 'Não'
                    print('Resposta computada.')
                    break
        suspeitos.append(perguntas.copy())
        perguntas.clear()
        break
print(f'{'Pessoas':<16}{'Sim':<8}{'Status'}')
print('-' * 30)
for i, v in enumerate(suspeitos):
    sim = list(v.values()).count('Sim')
    if sim <= 1:
        status = 'Inocente'
    elif sim == 2:
        status = 'Suspeito'
    elif sim <= 4:
        status = 'Cúmplice'
    else:
        status = 'Assassino'
    print(f'Pessoa {i + 1:<10}{sim:<6}{status}')'''

#53. Faça um programa que leia um número indeterminado de valores, correspondentes a notas, 
# encerrando a entrada de dados quando for informado um valor igual a -1 (que não deve ser armazenado). Após esta entrada de dados, faça:
#Mostre a quantidade de valores que foram lidos;
#Exiba todos os valores na ordem em que foram informados, um ao lado do outro;
#Exiba todos os valores na ordem inversa à que foram informados, um abaixo do outro;
#Calcule e mostre a soma dos valores;
#Calcule e mostre a média dos valores;
#Calcule e mostre a quantidade de valores acima da média calculada;
#Calcule e mostre a quantidade de valores abaixo de sete;
#Encerre o programa com uma mensagem;
'''notas = []
while True:
    while True:
        try:
            nota = float(input('Informe uma nota de 0 a 10: '))
            if nota < 0 or nota > 10:
                print('Nota Inválida.')
            else:
                print('Nota Cadastrada.')
                notas.append(nota)
                break
        except ValueError:
            print('Nota Inválida.')
    while True:
        r = str(input('Deseja cadastrar outra nota? [S/N] ')).strip().upper()
        if len(r) == 0 or r[0] not in 'SN':
            print('Resposta não cadastrada.')
        else:
            break
    if r == 'N':
        print('Obrigado pela atenção!!!')
        break
print(f'Foram cadastradas {len(notas)} notas no sistema.')
print(f'As notas cadastradas foram: {', '.join(map(str, notas))}.')
média = sum(notas) / len(notas)
notas.reverse()
print('As notas cadastradas, na ordem inversa,  foram:')
for i, v in enumerate(notas):
    print(f'{v}')
print(f'A soma dos valores é igual a: {sum(notas)}.')
print(f'A média das notas é igual a: {média}.')
print('As notas acima da média foram:')
for i, v in enumerate(notas):
    if v > média:
        print(f'{v}.', end=', ')
print('\nAs notas abaixo de 7.0 foram:')
for i, v in enumerate(notas):
    if v < 7.0:
        print(f'{v}.', end=', ')
print('\nVolte sempre!!!')'''

#54. Utilize uma lista para resolver o problema a seguir. Uma empresa paga seus vendedores com base em comissões. 
# O vendedor recebe $200 por semana mais 9 por cento de suas vendas brutas daquela semana. 
# Por exemplo, um vendedor que teve vendas brutas de $3000 em uma semana recebe $200 mais 9 por cento de $3000, ou seja, um total de $470. 
# Escreva um programa (usando um array de contadores) que determine quantos vendedores receberam salários nos seguintes intervalos de valores:
#$200 - $299
#$300 - $399
#$400 - $499
#$500 - $599
#$600 - $699
#$700 - $799
#$800 - $899
#$900 - $999
#$1000 em diante
#Desafio: Crie ma fórmula para chegar na posição da lista a partir do salário, sem fazer vários ifs aninhados.

'''contadores = [0] * 9
faixas = ['R$200-R$299','R$300-R$399','R$400-R$499','R$500-R$599',
          'R$600-R$699','R$700-R$799','R$800-R$899','R$900-R$999','R$1000+']
while True:
    try:
        vendas = float(input('Qual o valor de vendas brutas do vendedor (0 para encerrar): '))
        if vendas < 0:
            print('Valor inválido.')
        elif vendas == 0:
            break
        else:
            salario = 200 + 0.09 * vendas
            indice = min(int((salario - 200) // 100), 8)
            contadores[indice] += 1  # incrementa o contador da faixa correta
            print(f'Salário calculado: R${salario:.2f}')
    except ValueError:
        print('Valor inválido.')
print(f'\n{"Faixa":<15}{"Vendedores"}')
print('-' * 25)
for f, c in zip(faixas, contadores):
    print(f'{f:<15}{c}')'''

#55. Em uma competição de salto em distância cada atleta tem direito a cinco saltos. 
# O resultado do atleta será determinado pela média dos cinco valores restantes. 
# Você deve fazer um programa que receba o nome e as cinco distâncias alcançadas pelo atleta em seus saltos e depois informe o nome, 
# os saltos e a média dos saltos. O programa deve ser encerrado quando não for informado o nome do atleta. 
# A saída do programa deve ser conforme o exemplo abaixo:
#Atleta: Rodrigo Curvêllo
#Primeiro Salto: 6.5 m
#Segundo Salto: 6.1 m
#Terceiro Salto: 6.2 m
#Quarto Salto: 5.4 m
#Quinto Salto: 5.3 m

#Resultado final:
#Atleta: Rodrigo Curvêllo
#Saltos: 6.5 - 6.1 - 6.2 - 5.4 - 5.3
#Média dos saltos: 5.9 m
'''atletas = []
salto = {}
saltos = []
while True:
    while True:
        nome = str(input('Digite o nome do atleta: ')).strip().title()
        if nome == '':
            print('Nome Inválido.')
        elif any(c.isdigit() for c in nome):
            print('Nome Inválido.')
        else:
            atletas.append(nome)
            print('Nome Cadastrado.')
            break
    for x in range(1, 6):
        while True:
            try:
                salto['Salto'] = float(input(f'Digite o resultado do {x}º salto: '))
                if salto['Salto'] < 0 or salto['Salto'] > 10.0:
                    print('Salto fora dos parâmetros.')
                else:
                    if x == 1:
                        salto['S1'] = salto.pop('Salto')
                        print('Salto Cadastrado.')
                        break
                    elif x == 2:
                        salto['S2'] = salto.pop('Salto')
                        print('Salto Cadastrado.')
                        break
                    elif x == 3:
                        salto['S3'] = salto.pop('Salto')
                        print('Salto Cadastrado.')
                        break
                    elif x == 4:
                        salto['S4'] = salto.pop('Salto')
                        print('Salto Cadastrado.')
                        break
                    else:
                        salto['S5'] = salto.pop('Salto')
                        print('Salto Cadastrado.')
                        break
            except ValueError:
                print('Operação Inválida.')
    saltos.append(salto.copy())
    salto.clear()
    while True:
        r = str(input('Deseja cadastrar outro atleta? [S/N] ')).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            break
        else:
            print('Resposta Inválida.')
    if r == 'N':
        print('Programa Encerrado.')
        break
print()
soma = []
resultado = []
combinadas = list(zip(atletas, saltos))
for i, v in enumerate(combinadas):
    for d in v[1].values():
        soma.append(d)
    média = sum(soma) / len(soma)
    resultado.append(média)
    soma.clear()
resultado_final = list(zip(atletas, saltos, resultado))
for i, v in enumerate(resultado_final):
    print(f'Atleta: {v[0]}.')
    for j, (k, d) in enumerate(v[1].items()):
        print(f'{j + 1}º Salto: {d}')
    print('Resultado Final!!!')
    print(f'Atleta: {v[0]}.')
    print(f'Saltos: {' - '.join(map(str, v[1].values()))}')
    print(f'Média final: {v[2]:.2f}.')
    print()'''

#56. Uma grande emissora de televisão quer fazer uma enquete entre os seus telespectadores para saber qual o melhor jogador após cada jogo. 
# Para isto, faz-se necessário o desenvolvimento de um programa, que será utilizado pelas telefonistas, para a computação dos votos. 
# Sua equipe foi contratada para desenvolver este programa, utilizando a linguagem de programação Python. 
# Para computar cada voto, a telefonista digitará um número, entre 1 e 23, correspondente ao número da camisa do jogador. 
# Um número de jogador igual zero, indica que a votação foi encerrada. Se um número inválido for digitado, o programa deve ignorá-lo, 
# mostrando uma breve mensagem de aviso, e voltando a pedir outro número. Após o final da votação, o programa deverá exibir:
#O total de votos computados;
#Os númeos e respectivos votos de todos os jogadores que receberam votos;
#O percentual de votos de cada um destes jogadores;
#O número do jogador escolhido como o melhor jogador da partida, juntamente com o número de votos e o percentual de votos dados a ele.
#Enquete: Quem foi o melhor jogador?

#Número do jogador (0=fim): 9
#Número do jogador (0=fim): 10
#Número do jogador (0=fim): 9
#Número do jogador (0=fim): 10
#Número do jogador (0=fim): 11
#Número do jogador (0=fim): 10
#Número do jogador (0=fim): 50
#Informe um valor entre 1 e 23 ou 0 para sair!
#Número do jogador (0=fim): 9
#Número do jogador (0=fim): 9
#Número do jogador (0=fim): 0

#Resultado da votação:
#Foram computados 8 votos.
#Jogador Votos           %
#9               4               50,0%
#10              3               37,5%
#11              1               12,5%
#O melhor jogador foi o número 9, com 4 votos, correspondendo a 50% do total de votos.

'''votação = [0] * 11
while True:
    try:
        voto = int(input('Vote no número do seu jogador entre 1 e 11 (0 para encerrar): '))
        if voto == 0:
            print('Programa Encerrado.')
            break
        elif 1 <= voto <= 11:
            print('Voto Cadastrado.')
            indice = min(int(voto - 1), 10)
            votação[indice] += 1
        else:
            print('Voto Inválido. Tente Novamente.')
    except ValueError:
        print('Voto Inválido. Tente Novamente.')
print()
print(f'O total de votos computados foi de: {sum(votação)} votos.')
for i, v in enumerate(votação):
    if v == 0:
        pass
    else:
        print(f'O camisa {i + 1} recebeu {v} voto(s) que corresponde a {(v / sum(votação) * 100):.2f}%.')
print()
max_votos = max(votação)
melhor    = votação.index(max_votos) + 1
print(f'O melhor jogador da partida foi: O camisa {melhor} com {max_votos} voto(s) e {(max_votos / sum(votação) * 100):.2f}%.')'''

#57. Uma empresa de pesquisas precisa tabular os resultados da seguinte enquete feita a um grande quantidade de organizações:
#"Qual o melhor Sistema Operacional para uso em servidores?"
#As possíveis respostas são:
#1- Windows Server
#2- Unix
#3- Linux
#4- Netware
#5- Mac OS
#6- Outro
#Você foi contratado para desenvolver um programa que leia o resultado da enquete e informe ao final o resultado da mesma. 
# O programa deverá ler os valores até ser informado o valor 0, que encerra a entrada dos dados. 
# Não deverão ser aceitos valores além dos válidos para o programa (0 a 6). 
# Os valores referentes a cada uma das opções devem ser armazenados num vetor. 
# Após os dados terem sido completamente informados, o programa deverá calcular a percentual de cada um dos concorrentes e informar 
# o vencedor da enquete. O formato da saída foi dado pela empresa, e é o seguinte:

#Sistema Operacional     Votos   %
#-------------------     -----   ---
#Windows Server           1500   17%
#Unix                     3500   40%
#Linux                    3000   34%
#Netware                   500    5%
#Mac OS                    150    2%
#Outro                     150    2%
#-------------------     -----
#Total                    8800

#O Sistema Operacional mais votado foi o Unix, com 3500 votos, correspondendo a 40% dos votos.
"""votação = [0] * 6
sistemas = ['Windows Server', 'Unix', 'Linux', 'Netware', 'Mac OS', 'Outro']
while True:
    try:
        print('''Qual o melhor Sistema Operacional para uso em servidores? (0 para encerrar)
As possíveis respostas são:
1- Windows Server
2- Unix
3- Linux
4- Netware
5- Mac OS
6- Outro''')
        voto = int(input('Digite seu voto: '))
        if voto < 0 or voto > 6:
            print('Voto Inválido.')
        elif voto == 0:
            print('Programa Encerrado.')
            break
        else:
            print('Voto Cadastrado.')
            indice = min(int(voto - 1), 10)
            votação[indice] += 1
    except ValueError:
        print('Voto Inválido.')
print()
print(f'{'Sistemas':<15}{'Votos':>10}{'%':>10}')
print('-' * 40)
for s, v in zip(sistemas, votação):
        print(f'{s:<15}{v:>10}{(v / sum(votação) * 100):>10.2f}')
print('-' * 40)
print(f'{'Total':<15}{sum(votação):>10}{'100%':>10}')
print()
resultado = list(zip(sistemas, votação))
vencedor = max(resultado, key=lambda x: x[1])
print(f'O sistema mais votado foi: {vencedor[0]} com {vencedor[1]} voto(s) e {(vencedor[1] / sum(votação)) * 100:.2f}%.')"""

#58. As Organizações Tabajara resolveram dar um abono aos seus colaboradores em reconhecimento ao bom resultado alcançado durante 
# o ano que passou. Para isto contratou você para desenvolver a aplicação que servirá como uma projeção de quanto será gasto com 
# o pagamento deste abono.
#Após reuniões envolvendo a diretoria executiva, a diretoria financeira e os representantes do sindicato laboral, 
# chegou-se a seguinte forma de cálculo:
#a.Cada funcionário receberá o equivalente a 20% do seu salário bruto de dezembro; 
# a.O piso do abono será de 100 reais, isto é, aqueles funcionários cujo salário for muito baixo, recebem este valor mínimo; 
# Neste momento, não se deve ter nenhuma preocupação com colaboradores com tempo menor de casa, descontos, impostos ou outras 
# particularidades. Seu programa deverá permitir a digitação do salário de um número indefinido (desconhecido) de salários. 
# Um valor de salário igual a 0 (zero) encerra a digitação. Após a entrada de todos os dados o programa deverá calcular o valor do abono 
# concedido a cada colaborador, de acordo com a regra definida acima. Ao final, o programa deverá apresentar:
#O salário de cada funcionário, juntamente com o valor do abono;
#O número total de funcionário processados;
#O valor total a ser gasto com o pagamento do abono;
##O número de funcionário que receberá o valor mínimo de 100 reais;
#O maior valor pago como abono; A tela abaixo é um exemplo de execução do programa, apenas para fins ilustrativos. 
# Os valores podem mudar a cada execução do programa.
#Projeção de Gastos com Abono
#============================

#Salário: 1000
#Salário: 300
#Salário: 500
#Salário: 100
#Salário: 4500
#Salário: 0

#Salário    - Abono   
#R$ 1000.00 - R$  200.00
#R$  300.00 - R$  100.00
#R$  500.00 - R$  100.00
#R$  100.00 - R$  100.00
#R$ 4500.00 - R$  900.00

#Foram processados 5 colaboradores
#Total gasto com abonos: R$ 1400.00
#Valor mínimo pago a 3 colaboradores
#Maior valor de abono pago: R$ 900.00

'''salários = []
abonos = []
while True:
    try:
        salário = float(input('Digite o seu salário para calcular seu abono (0 para encerrar): R$ '))
        if salário < 0 or 0 < salário < 100:
            print('Salário Inválido.')
        elif salário == 0:
            print('Programa Encerrado.')
            break
        else:
            print('Salário Cadastrado.')
            salários.append(salário)
            abono = salário * 0.20
            if abono < 100:
                abono = 100
                abonos.append(abono)
            else:
                abonos.append(abono)
    except ValueError:
        print('Salário Inválido.')
resultado = list(zip(salários, abonos))
print(f'{'Salários':<10}'f'{'-':^10}'f'{'Abono':<10}')
print('-' * 40)
for s, a in enumerate(resultado):
    print(f'R${a[0]:<8.2f}'f'{'-':^10}'f'R${a[1]:<8.2f}')
print('-' * 40)
print(f'Foram processados {len(salários)} colaboradores.')
print(f'Cálculo total dos abonos: R${sum(abonos):.2f}.')
print(f'{abonos.count(100)} colaboradores ganharam o valor mínimo.')
print(f'O maior valor de abono foi de: R${max(abonos):.2f}.')'''

#59. Faça um programa que carregue uma lista com os modelos de cinco carros (exemplo de modelos: FUSCA, GOL, VECTRA etc). 
# Carregue uma outra lista com o consumo desses carros, isto é, quantos quilômetros cada um desses carros faz com um litro de combustível. 
# Calcule e mostre:
#O modelo do carro mais econômico;
#Quantos litros de combustível cada um dos carros cadastrados consome para percorrer uma distância de 1000 quilômetros e quanto isto custará, 
# considerando um que a gasolina custe R$ 2,25 o litro. Abaixo segue uma tela de exemplo. O disposição das informações deve ser o mais próxima 
# possível ao exemplo. Os dados são fictícios e podem mudar a cada execução do programa.
#Comparativo de Consumo de Combustível

#Veículo 1
#Nome: fusca
#Km por litro: 7
#Veículo 2
#Nome: gol
#Km por litro: 10
#Veículo 3
#Nome: uno
#Km por litro: 12.5
#Veículo 4
#Nome: Vectra
#Km por litro: 9
#Veículo 5
#Nome: Corsa
#Km por litro: 14.5

#Relatório Final
# 1 - fusca           -    7.0 -  142.9 litros - R$ 321.43
# 2 - gol             -   10.0 -  100.0 litros - R$ 225.00
# 3 - uno             -   12.5 -   80.0 litros - R$ 180.00
# 4 - vectra          -    9.0 -  111.1 litros - R$ 250.00
# 5 - peugeout        -   14.5 -   69.0 litros - R$ 155.17
#O menor consumo é do peugeout

'''carros = ['Fusca', 'Gol', 'Uno', 'Vectra', 'Corsa']
autonomia = [7, 10, 12.5, 9, 14.5]
tabela = dict(zip(carros, autonomia))
for i, (k, v) in enumerate(tabela.items()):
    print(f'Veículo {i + 1}:')
    print(f'Nome: {k}.')
    print(f'Km por litro: {v}Km/l.')
print()
print(f'{'Nº':<2}{'-':^3}{'Nome':<7}{'-':^3}{'Autonomia em 1000Km':<21}{'-':<11}{'Custo total':<8}')
print('-' * 60)
for i, (k, v) in enumerate(tabela.items()):
    print(f'{i + 1:<2}{'-':^3}{k:<7}{'-':^3}{1000 / v:<5.1f}{'litros':>7}{'-':^20}{'R$':<3}{(1000 / v) * 7.19:<6.2f}')
print('-' * 60)
mais_economico  = max(tabela.items(), key=lambda x: x[1])
menos_economico = min(tabela.items(), key=lambda x: x[1])
print(f'Mais econômico : {mais_economico[0]} com {mais_economico[1]}km/l.')
print(f'Menos econômico: {menos_economico[0]} com {menos_economico[1]}km/l.')'''

#60. Sua organização acaba de contratar um estagiário para trabalhar no Suporte de Informática, com a intenção de fazer um levantamento 
# nas sucatas encontradas nesta área. A primeira tarefa dele é testar todos os cerca de 200 mouses que se encontram lá, testando e anotando 
# o estado de cada um deles, para verificar o que se pode aproveitar deles.
#Foi requisitado que você desenvolva um programa para registrar este levantamento. 
# O programa deverá receber um número indeterminado de entradas, cada uma contendo: um número de identificação do mouse o tipo de defeito:
#necessita da esfera;
#necessita de limpeza; 
# a.necessita troca do cabo ou conector; 
# a.quebrado ou inutilizado 
# Uma identificação igual a zero encerra o programa. Ao final o programa deverá emitir o seguinte relatório:
#Quantidade de mouses: 100

#Situação                        Quantidade              Percentual
#1- necessita de leitor                  40                     40%
#2- necessita de limpeza                 30                     30%
#3- necessita troca do cabo ou conector  15                     15%
#4- quebrado ou inutilizado              15                     15%

"""estado = ['Leitor', 'Limpeza', 'Cabo/Conector', 'Inutilizado']
quantidade = [0] * 4
while True:
    try:
        print('''Digite o número correspondente ao tipo de defeito (0 para encerrar):
[1] Necessita de leitor
[2] Necessita de limpeza
[3] Necessita troca de cabo ou conector
[4] Quebrado ou inutilizado''')
        mouse = int(input('Condição: '))
        if mouse < 0 or mouse > 4:
            print('Opção Inválida.')
        elif mouse == 0:
            print('Programa Encerrado.')
            break
        else:
            print('Condição Cadastrada.')
            indice = min(int(mouse - 1), 3)
            quantidade[indice] += 1
    except ValueError:
        print('Opção Inválida.')
manutenção = dict(zip(estado, quantidade))
print(f'Quantidade de Mouse analisados: {sum(quantidade)}.')
print()
print(f'{'Situação':<15}{'Quantidade':>15}{'Percentual':>20}')
print('-' * 60)
for i, (k, v) in enumerate(manutenção.items()):
    print(f'{i + 1:<2}{k:<13}{v:>15}{(v / sum(quantidade)) * 100:>15.2f}{'%'}')"""

#61. A ACME Inc., uma empresa de 500 funcionários, está tendo problemas de espaço em disco no seu servidor de arquivos. 
# Para tentar resolver este problema, o Administrador de Rede precisa saber qual o espaço ocupado pelos usuários, e identificar os usuários 
# com maior espaço ocupado. Através de um programa, baixado da Internet, ele conseguiu gerar o seguinte arquivo, chamado "usuarios.txt":
#alexandre       456123789
#anderson        1245698456
#antonio         123456456
#carlos          91257581
#cesar           987458
#rosemary        789456125
#Neste arquivo, o nome do usuário possui 15 caracteres. A partir deste arquivo, você deve criar um programa que gere um relatório, 
#chamado "relatório.txt", no seguinte formato:

#ACME Inc.               Uso do espaço em disco pelos usuários
#------------------------------------------------------------------------
#Nr.  Usuário        Espaço utilizado     % do uso

#1    alexandre       434,99 MB             16,85%
#2    anderson       1187,99 MB             46,02%
#3    antonio         117,73 MB              4,56%
#4    carlos           87,03 MB              3,37%
#5    cesar             0,94 MB              0,04%
#6    rosemary        752,88 MB             29,16%

#Espaço total ocupado: 2581,57 MB
#Espaço médio ocupado: 430,26 MB
#O arquivo de entrada deve ser lido uma única vez, e os dados armazenados em memória, caso sejam necessários, de forma a agilizar a execução 
#do programa. A conversão da espaço ocupado em disco, de bytes para megabytes deverá ser feita através de uma função separada, 
#que será chamada pelo programa principal. O cálculo do percentual de uso também deverá ser feito através de uma função, 
#que será chamada pelo programa principal.

'''usuários = {'Alexandre': 456123789,
            'Anderson': 1245698456,
            'Antônio': 123456456,
            'Carlos': 91257581,
            'César': 987458,
            'Rosemary': 789456125}
print(f'{'ACME Inc.':<10}{'Uso do espaço no servidor pelos usuáios.':>60}')
print('-' * 70)
print(f'{'Nº':<5}{'Usuário':<15}{'Espaço Utilizado':>25}{'% de uso':>25}')
print('-' * 70)
for i, (k, v) in enumerate(usuários.items()):
    print(f'{i + 1:<5}{k:<15}{v * 10**-6:>22.2f} MB{v / (sum(usuários.values())) * 100:>23.2f} %')
print('-' * 70)
espaço_total = []
for v in usuários.values():
    espaço_total.append(v)
print(f'Espaço Total Ocupado: {sum(espaço_total) * 10**-6:.2f} MB.')
print(f'Espaço Médio Ocupado: {sum(espaço_total) / len(espaço_total) * 10**-6:.2f} MB.')'''

#62. Faça um programa que simule um lançamento de dados. Lance o dado 100 vezes e armazene os resultados em um vetor . 
# Depois, mostre quantas vezes cada valor foi conseguido. Dica: use um vetor de contadores(1-6) e uma função para gerar numeros aleatórios, 
# simulando os lançamentos dos dados.
'''from random import randint
resultados = []
for x in range(1, 101):
    resultados.append(randint(1, 6))
print(resultados)
print(f'O valor 1 foi conseguido {resultados.count(1)} vezes.')
print(f'O valor 2 foi conseguido {resultados.count(2)} vezes.')
print(f'O valor 3 foi conseguido {resultados.count(3)} vezes.')
print(f'O valor 4 foi conseguido {resultados.count(4)} vezes.')
print(f'O valor 5 foi conseguido {resultados.count(5)} vezes.')
print(f'O valor 6 foi conseguido {resultados.count(6)} vezes.')'''

#63. Escreva uma função, chamada contaVoigais, que conta todas as vogais presentes no texto recebido como parâmetro e retorna um dicionário 
# contendo a quantidade de cada vogal. Escreva um programa a fim de testar sua função, e exiba, no fim, os dados do dicionário retornado.
'''vogais = []
vogal = ['A', 'E', 'I', 'O', 'U']
contador = [0] * 5
while True:
    texto = str(input('Digite um texto: ')).strip().upper()
    if texto == '':
        print('Texto Inválido.')
    elif not any(c.isalpha() for c in texto):
        print('Texto Inválido.')
    else:
        print('Texto cadastrado.')
        break
for i, v in enumerate(texto):
    if v in 'AEIOUÁÉÍÓÚÀÈÌÒÙÂÊÎÔÛÃÕÄËÏÖÜ':
        vogais.append(v)
        if v in 'AÁÀÂÃÄ':
            contador[0] += 1
        elif v in 'EÉÈÊË':
            contador[1] += 1
        elif v in 'IÍÌÎÏ':
            contador[2] += 1
        elif v in 'OÓÒÔÛÕÖ':
            contador[3] += 1
        elif v in 'UÚÙÛÜ':
            contador[4] += 1
ContadorVogal = dict(zip(vogal, contador))
print(ContadorVogal)
for k, v in ContadorVogal.items():
    print(f'A vogal {k} apareceu {v} vez(es).')'''

#64. Escreva um programa para armazenar uma agenda de telefones em um dicionário. Cada pessoa pode ter um ou mais telefones e a chave do 
# dicionário é o nome da pessoa. Seu programa deve ter as seguintes funções: ­

#incluirNovoNome – essa função acrescenta um novo nome na agenda, com um ou mais telefones. 
# Ela deve receber como argumentos o nome e os telefones. ­

#incluirTelefone – essa função acrescenta um telefone em um nome existente na agenda. 
# Caso o nome não exista na agenda, você deve perguntar se a pessoa deseja incluí-­lo. 
# Caso a resposta seja afirmativa, use a função anterior para incluir o novo nome. ­

#excluirTelefone – essa função exclui um telefone de uma pessoa que já está na agenda. Se a pessoa tiver apenas um telefone, 
# ela deve ser excluída da agenda. ­

#excluirNome – essa função exclui uma pessoa da agenda. ­

#consultarTelefone – essa função retorna os telefones de uma pessoa na agenda.

"""nome = []
telefone1 = []
telefone2 = []
agenda_final = []
while True:
    while True:
        try:
            print('Bem Vindo a sua Agenda Telefônica!')
            ação = int(input('''Qual ação deseja realizar?
[1] Incluir Novo Contato
[2] Incluir Telefone
[3] Excluir Telefone
[4] Excluir Contato
[5] Consultar Agenda
[6] Encerrar Programa
Opção: '''))
            if ação <= 0 or ação > 6:
                print('Ação Inválida.')
            else:
                break                
        except ValueError:
            print('Ação Inválida.')
    if ação == 1:
        print()
        while True:
            pessoa = str(input('Digite o nome do contato: ')).strip().title()
            if pessoa == '':
                print('Nome Inválido.')
            elif not any(c.isalpha() for c in pessoa):
                print('Nome deve conter ao menos uma letra.')
            else:
                nome.append(pessoa)
                while True:
                    tel1 = str(input('Telefone (formato (99)99999-9999): \n')).strip()
                    if tel1 == '' or '-' not in tel1:
                        print('Número Inválido.')
                    elif '(' not in tel1 or ')' not in tel1:
                        print('Número Inválido.')
                    elif any(c.isalpha() for c in tel1):
                        print('Número de telefone não pode conter letras.')
                    elif len(tel1) != 14:
                        print('Número Inválido.')
                    else:
                        telefone1.append(tel1)
                        print('Número salvo com sucesso!')
                        print()
                        break
                while True:
                    r = str(input('Deseja adicionar um segundo telefone? [S/N] ')).strip().upper()
                    if r == '' or r[0] not in 'SN':
                        print('Resposta Inválida.')
                    elif r[0] == 'S':
                        while True:
                            tel2 = str(input('Telefone (formato (99)99999-9999): \n')).strip()
                            if tel2 == '' or '-' not in tel2:
                                print('Número Inválido.')
                            elif '(' not in tel2 or ')' not in tel2:
                                print('Número Inválido.')
                            elif any(c.isalpha() for c in tel2):
                                print('Número de telefone não pode conter letras.')
                            elif len(tel2) != 14:
                                print('Número Inválido.')
                            else:
                                telefone2.append(tel2)
                                print('Número salvo com sucesso!')
                                print()
                                break
                        break
                    elif r[0] == 'N':
                        print('Contato salvo com sucesso!')
                        telefone2.append('Não Cadastrado')
                        print()
                        break
                for n, t1, t2 in zip(nome, telefone1, telefone2):
                    agenda_final.append({n: {'Tel1': t1, 'Tel2': t2}})
                nome.clear()
                telefone1.clear()
                telefone2.clear()
                break
    if ação == 2:
        print()
        if not agenda_final:
            print('Sua agenda telefônica está vazia.')
        else:
            for i, d in enumerate(agenda_final):
                for k, v in d.items():
                    print(f'{i + 1}. {k}: {v["Tel1"]} | {v['Tel2']}')
            while True:        
                print()
                try:
                    opção = int(input('Qual contato você deseja mudar/adicionar telefone? (0 para adicionar um novo contato) \n'))
                    if opção > len(agenda_final) or opção < 0:
                        print('Contato Inexistente.')
                    elif opção == 0:
                        while True:
                            pessoa = str(input('Digite o nome do contato: ')).strip().title()
                            if pessoa == '':
                                print('Nome Inválido.')
                            elif not any(c.isalpha() for c in pessoa):
                                print('Nome deve conter ao menos uma letra.')
                            else:
                                nome.append(pessoa)
                                while True:
                                    tel1 = str(input('Telefone (formato (99)99999-9999): \n')).strip()
                                    if tel1 == '' or '-' not in tel1:
                                        print('Número Inválido.')
                                    elif '(' not in tel1 or ')' not in tel1:
                                        print('Número Inválido.')
                                    elif any(c.isalpha() for c in tel1):
                                        print('Número de telefone não pode conter letras.')
                                    elif len(tel1) != 14:
                                        print('Número Inválido.')
                                    else:
                                        telefone1.append(tel1)
                                        print('Número salvo com sucesso!')
                                        print()
                                        break
                                while True:
                                    r = str(input('Deseja adicionar um segundo telefone? [S/N] ')).strip().upper()
                                    if r == '' or r[0] not in 'SN':
                                        print('Resposta Inválida.')
                                    elif r[0] == 'S':
                                        while True:
                                            tel2 = str(input('Telefone (formato (99)99999-9999): \n')).strip()
                                            if tel2 == '' or '-' not in tel2:
                                                print('Número Inválido.')
                                            elif '(' not in tel2 or ')' not in tel2:
                                                print('Número Inválido.')
                                            elif any(c.isalpha() for c in tel2):
                                                print('Número de telefone não pode conter letras.')
                                            elif len(tel2) != 14:
                                                print('Número Inválido.')
                                            else:
                                                telefone2.append(tel2)
                                                print('Número salvo com sucesso!')
                                                print()
                                                break
                                        break
                                    elif r[0] == 'N':
                                        print('Contato salvo com sucesso!')
                                        telefone2.append('Não Cadastrado')
                                        print()
                                        break
                                for n, t1, t2 in zip(nome, telefone1, telefone2):
                                    agenda_final.append({n: {'Tel1': t1, 'Tel2': t2}})
                                nome.clear()
                                telefone1.clear()
                                telefone2.clear()
                                break
                        break
                    else:
                        contato_sel = agenda_final[opção - 1]
                        for k, v in contato_sel.items():
                            nome_sel = k
                            tel_sel = v
                        print(f'Contato: {nome_sel}')
                        print(f'Tel1: {tel_sel['Tel1']}')
                        print(f'Tel2: {tel_sel['Tel2']}')
                        while True:
                                try:
                                    print('Alterar qual telefone?\n[1] Tel1\n[2] Tel2')
                                    sel = int(input('Digite a opção: '))
                                    if sel not in [1, 2]:
                                        print('Opção Inválida.')
                                    else:
                                        chave = f'Tel{sel}'
                                        while True:
                                            novo_tel = str(input(f'Novo {chave} (formato (99)99999-9999): \n')).strip()
                                            if novo_tel == '' or '-' not in novo_tel:
                                                print('Número Inválido.')
                                            elif '(' not in novo_tel or ')' not in novo_tel:
                                                print('Número Inválido.')
                                            elif any(c.isalpha() for c in novo_tel):
                                                print('Número de telefone não pode conter letras.')
                                            elif len(novo_tel) != 14:
                                                print('Número Inválido.')
                                            else:
                                                tel_sel[chave] = novo_tel
                                                print('Telefone atualizado com sucesso!')
                                                print()
                                                break
                                        break    
                                except ValueError:
                                    print('Opção Inválida.')
                        break
                except ValueError:
                    print('Contato Inexistente.')
    if ação == 3:
        print()
        if not agenda_final:
            print('Sua agenda telefônica está vazia.')
        else:
            for i, d in enumerate(agenda_final):
                for k, v in d.items():
                    print(f'{i + 1}. {k}: {v["Tel1"]} | {v['Tel2']}')
            while True:
                print()
                try:
                    opc = int(input('Qual contato você deseja excluir um telefone? \n'))
                    if opc > len(agenda_final) or opc <= 0:
                        print('Contato Inexistente.')
                    else:
                        contact_sel = agenda_final[opc - 1]
                        for k, v in contact_sel.items():
                            nom_sel = k
                            tele_sel = v
                        print(f'Contato: {nom_sel}')
                        print(f'Tel1: {tele_sel['Tel1']}')
                        print(f'Tel2: {tele_sel['Tel2']}')
                        while True:
                            print()
                            try:
                                print('Excluir qual telefone?\n[1] Tel1\n[2] Tel2')
                                sele = int(input('Digite a opção: '))
                                if sele not in [1, 2]:
                                    print('Opção Inválida.')
                                else:
                                    if sele == 1:
                                        if tele_sel['Tel2'] == 'Não Cadastrado':
                                            agenda_final.pop(opc - 1)
                                            break
                                        else:
                                            tele_sel['Tel1'] = tele_sel['Tel2']
                                            tele_sel['Tel2'] = 'Não Cadastrado'
                                            print('Tel1 excluído. Tel2 promovido para Tel1')
                                            print()
                                            break
                                    elif sele == 2:
                                        if tele_sel['Tel2'] == 'Não Cadastrado':
                                            print('Tel2 não está cadastrado neste contato.')
                                            print()
                                        else:
                                            tele_sel['Tel2'] = 'Não Cadastrado'
                                            print('Tel2 excluído com sucesso.')
                                            print()
                                        break
                            except ValueError:
                                print('Opção Inválida.')
                        break
                except ValueError:
                    print('Opção Inválida.')
    if ação == 4:
        print()
        if not agenda_final:
            print('Sua agenda telefônica está vazia.')
        else:
            for i, d in enumerate(agenda_final):
                for k, v in d.items():
                    print(f'{i + 1}. {k}: {v["Tel1"]} | {v['Tel2']}')
            while True:
                print()
                try:
                    option = int(input('Qual contato você deseja excluir permanentemente?\n'))
                    if option > len(agenda_final) or option <= 0:
                        print('Contato Inexistente.')
                    else:
                        contact_select = agenda_final[option - 1]
                        for k, v in contact_select.items():
                            nom_sel = k
                            tele_sel = v
                        print(f'Contato: {nom_sel}')
                        print(f'Tel1: {tele_sel['Tel1']}')
                        print(f'Tel2: {tele_sel['Tel2']}')
                        while True:
                            print()
                            try:
                                r1 = int(input('Você tem certeza?\n[1] Sim\n[2] Não\nDigite sua opção: '))
                                if r1 == 1:
                                    agenda_final.pop(option - 1)
                                    print('Contato excluído com sucesso.')
                                    print()
                                    break
                                elif r1 == 2:
                                    print('Contato não excluído.')
                                    print()
                                    break
                                else:
                                    print('Opção Inválida.')
                            except ValueError:
                                print('Opção Inválida.')
                        break
                except ValueError:
                    print('Opção Inválida.')
    if ação == 5:
        print()
        if not agenda_final:
            print('Sua agenda telefônica está vazia.')
        else:
            print('A sua agenda telefônica está listada abaixo:')
            for i, d in enumerate(agenda_final):
                for k, v in d.items():
                    print(f'{i + 1}. {k}: {v["Tel1"]} | {v['Tel2']}')
            print()
    if ação == 6:
        print()
        print('Programa Encerrado.')
        break"""

#65. A conta do cartão de crédito de uma pessoa pode ser modelada por um dicionário com os campos saldo, com o saldo devedor da conta, 
# transações, com o número de transações que gerou esse saldo, e média, com a média de gastos por transação. 
# Escreva uma função compra, que recebe como parâmetros o dicionário com a conta e o valor da compra e retorna um novo dicionário 
# para aquela conta, com o saldo devedor, número de transações e média de gastos atualizados.

"""cartão_de_crédito = {'Saldo': 0, 'Transações': 0, 'Média': 0, 'Limite': 10000, 'Parcelas': [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]}
while True:
    while True:
        try:
            compra = float(input('Qual o valor da compra? R$'))
            if compra <= 0:
                print('Compra não processada.')
            elif compra > cartão_de_crédito['Limite']:
                print('Valor da compra excede o limite disponível.')
            else:
                print('Compra em processamento. Prossiga para o próximo passo.')
                print()
                break
        except ValueError:
            print('Compra não processada.')
    while True:
        try:
            parcela = int(input('''Pretende dividir em quantas parcelas?
    [1] 1x sem juros
    [2] 2x sem juros
    [3] 3x sem juros
    [4] 4x sem juros
    [5] 5x sem juros
    [6] 6x com juros
    [7] 7x com juros
    [8] 8x com juros
    [9] 9x com juros
    [10] 10x com juros
    [11] 11x com juros
    [12] 12x com juros
                                
    Quantidade: '''))
            if parcela < 1 or parcela > 12:
                print('Número de parcelas indisponível.')
            else:
                print('Processando compra.')
                break
        except ValueError:
            print('Compra não processada.')
    taxa_de_juros = 1.99
    if parcela <= 6:
        valor_parcela = compra / parcela
    else:    
        valor_parcela = compra * ((taxa_de_juros / 100) * (1 + (taxa_de_juros / 100)) ** parcela) / ((1 + (taxa_de_juros / 100)) ** parcela - 1)
    valor_total = valor_parcela * parcela
    saldo_devedor = float(f'{valor_total:.2f}')
    cartão_de_crédito['Limite'] = float(f'{(cartão_de_crédito['Limite'] - valor_total):.2f}')
    for x in range(parcela):
        cartão_de_crédito['Parcelas'][x] += float(f'{valor_parcela:.2f}')
    cartão_de_crédito['Saldo'] = float(f'{(cartão_de_crédito['Saldo'] + saldo_devedor):.2f}')
    cartão_de_crédito['Transações'] += 1
    cartão_de_crédito['Média'] = float(f'{(cartão_de_crédito['Saldo'] / cartão_de_crédito['Transações']):.2f}')
    print(cartão_de_crédito)"""

#66. Faça uma função que encontre todas as chaves que estão associadas a um determinado valor em um dicionário. 
# A função receberá no primeiro parâmetro o dicionário a ser analisado, e como segundo parâmetro o valor da chave a ser buscada. 
# A função retornará uma lista com as chaves encontradas, essa lista pode ter diversos valores, apenas um ou nenhum. 

'''dicio = {'a': 1, 'b': 2, 'c': 5, 'd': 6, 'e': 9}
while True:
    while True:
        try:
            valor = int(input('Qual valor de 1 a 10 você quer pesquisar no dicionário?\n'))
            if valor < 0 or valor > 10:
                print('Valor não permitido.')
            else:
                break
        except ValueError:
            print('Valor não permitido.')
    for k, v in dicio.items():
        if v == valor:
            print(f'A chave desse valor é a letra {k}.')
            break
    else:
        print('Esse valor não se encontra no dicionário.')'''

#67. Faça um programa que leia nomes de alunos e suas respectivas notas até que o nome ’oooo’ seja informado, após o fim da leitura, 
# imprima o nome do aluno que possui a maior nota. Obs.: Use dicionário para resolver essa questão.

'''alunos = {}
while True:
    while True:
        aluno = str(input('Digite o nome do aluno: ')).strip().title()
        if aluno == '':
            print('Nome Inválido.')
        elif any(c.isdigit() for c in aluno):
            print('Nome de aluno não pode ter números.')
        else:
            print('Nome Cadastrado.')
            break
    while True:
        try:
            nota = float(input('Qual foi a nota desse aluno?\n'))
            if nota < 0 or nota > 10:
                print('Nota Inválida.')
            else:
                print('Nota Cadastrada.')
                break
        except ValueError:
            print('Nota Inválida.')
    alunos[aluno] = nota
    while True:
        r = str(input('Deseja cadastrar outro aluno? [S/N] ')).strip().upper()
        if r == '':
            print('Resposta Inválida.')
        elif len(r) > 0 and r[0] in 'S':
            break
    if r[0] == 'N':
        print('Programa Encerrado.')
        break
    alunos[aluno] = nota
maior = 0
nome = ''
for k, v in alunos.items():
    if v > maior:
        maior = v
        nome = k
print(f'O aluno com a maior nota foi {nome} com {maior}.')'''

#68. 


