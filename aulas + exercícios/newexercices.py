#mundo 1
"""msg = 'olá mundo'
print(msg)"""

"""print('olá mundo')"""

"""nome = input('digite seu nome. ')
print(f'muito prazer em conhecer você, {nome}')"""

"""n1 = int(input('digite um número '))
n2 = int(input('digite outro número '))
s = n1 + n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2
print(f'o valor da soma entre {n1} e {n2} é {s}, \n a multiplicação é {m} \n e a divisão é {d:.3f}', end=' ')
print(f'o valor da divisão inteira é {di} e a exponeciação é {e}')"""

"""n = float(input('digite um número: '))
print(n)"""

"""a = input('digite algo: ')
print('a variável a só tem espaços?', a.isspace())
print('a variável a é alfabético?', a.isalpha())
print('a variável a é numérica?', a.isnumeric())
print('a variável a é alfanumérica?', a.isalnum())
print('a variável a é maiúcula?', a.isupper())
print('a variável a é minúscula?', a.islower())
print('a variável a é decimal?', a.isdecimal())
print('a variável a é capitalizada?', a.istitle())"""

"""c = int(input('digite um número: '))
ant = c - 1
suc = c + 1
print(f'o antecessor de {c} é {ant}, e o sucessor é {suc}')"""

"""c = int(input('digite um número: '))
print(f'o antecessor de {c} é {c-1}, e o sucessor é {c+1}')"""

"""c = int(input('digite um número: '))
d = c * 2
t = c * 3
print(f'o dobro de {c} é {d}, e o triplo é {t}')"""

"""c = int(input('digite um número: '))
print(f'o dobro de {c} é {c*2}, o triplo é {c*3} \ne a raiz quadrada é {c**(1/2):.3f}')"""

"""c = int(input('digite um número: '))
print(f'o dobro de {c} é {c*2}, o triplo é {c*3} \ne a raiz quadrada é {pow(c, 1/2):.3f}')"""

"""n1 = float(input('primeira nota: '))
n2 = float(input('segunda nota: '))
m = (n1 + n2) / 2
print(f'a média das notas é de: {m}')"""

"""n1 = float(input('primeira nota: '))
n2 = float(input('segunda nota: '))
print(f'a média das notas é de: {(n1 + n2) / 2:.1f}')"""

"""m = float(input('digite um valor em metros: '))
c = m * 100
mm = m * 1000
print(f'o valor em centímetros e em milímetros é, respectivamente, {c} e {mm}')"""

"""m = float(input('digite um valor em metros: '))
print(f'o valor em quilômetros é {m * 0.001:.0f}km')
print(f'o valor em hectômetros é {m * 0.01:.0f}hm')
print(f'o valor em decâmetros é {m * 0.1:.0f}dam')
print(f'o valor em decímetros é {m * 10:.0f}dm')
print(f'o valor em centímetros é {m * 100:.0f}cm')
print(f'o valor em milímetros é {m * 1000:.0f}mm')"""

"""k = int(input('digite um número: '))
tab = k * 0 , k * 1, k * 2, k * 3, k * 4, k * 5, k * 6, k * 7, k * 8, k * 9
print(f'a taboada de {k} é {tab}')"""

"""k = int(input('digite um número para ver sua taboada: '))
print('=' * 15)
print(f'{k} x {1:2} = {k*1}')
print(f'{k} x {2:2} = {k*2}')
print(f'{k} x {3:2} = {k*3}')
print(f'{k} x {4:2} = {k*4}')
print(f'{k} x {5:2} = {k*5}')
print(f'{k} x {6:2} = {k*6}')
print(f'{k} x {7:2} = {k*7}')
print(f'{k} x {8:2} = {k*8}')
print(f'{k} x {9:2} = {k*9}')
print(f'{k} x {10:2} = {k*10}')
print('=' * 15)"""

"""qr = float(input('quantos reais você tem? R$'))
cd = 5.29
qd = qr / cd
print(f'a quantia em dólar que você pode comprar é de: USD{qd:.2f}')"""

"""h = float(input('qual a altura da parede? '))
l = float(input('qual a largura da parede? '))
area = h * l
tinta = area / 2
print(f'a área da parede é de {area:.2f}m², e a quantidade de tinta necessária é de {tinta:.2f} litros.')"""

"""preco = float(input('digite o preço do produto: R$'))
desconto = 0.05
novopreco = preco - (preco * desconto)
print(f'o novo preço com desconto de 5% é de: R${novopreco:.2f}')"""

"""salario1 = float(input('digite o salário atual: R$'))
reajuste = 0.15
salario2 = salario1 + (salario1 * reajuste)
print(f'o novo salário com reajuste de 15% é de: R${salario2:.2f}')"""

"""tempC = float(input('Informe a temperatura em °C: '))
tempF = ((9*tempC)/5) + 32
print(f'A temperatura de {tempC} °C em Fahrenheit é de {tempF} °F')"""

"""dias = int(input('Quandos dias o carro ficou alugado? '))
km = float(input('Qauntos km foram percorridos? '))
valor = (dias*60)+(km*0.15)
print(f'O preço total a pagar é de: R${valor:.2f}')"""

"""import math
num = int(input('digite um número: '))
raiz = math.sqrt(num)
print(f'a raiz de {num} é igua a {raiz:.2f}.')"""

"""import math
num = int(input('digite um número: '))
quad = math.pow(num)
print(f'o quadrado de {num} é igua a {quad:.2f}.')"""

"""from math import sqrt, ceil
num = int(input('digite um número: '))
raiz = sqrt(num)
print(f'a raiz de {num} é igua a {ceil(raiz):.2f}.')"""

"""import random
num = random.random()
print(num)"""

""""import random
num = random.randint(1, 10)
print(num)"""

"""num = float(input('digite um valor: '))
print(f'o valor digitado foi {num} e a sua parte inteira é {int(num)}')"""

"""import math
num = float(input('digite um valor: '))
print(f'o valor digitado foi {num} e a sua parte inteira é {math.trunc(num)}')"""

"""from math import trunc
num = float(input('digite um valor: '))
print(f'o valor digitado foi {num} e a sua parte inteira é {trunc(num)}')"""

"""cat1 = float(input('digite o cateto 1: '))
cat2 = float(input('digite o cateto 2: '))
hip = ((cat1**2) + (cat2**2))**(1/2)
print(f'a hipotenusa do triângulo vale: {hip:.2f}.')"""

"""from math import sqrt
cat1 = float(input('digite o cateto 1: '))
cat2 = float(input('digite o cateto 2: '))
print(f'o valor da hipotenusa é de {sqrt((cat1**2)+(cat2**2)):.2f}')"""

"""from math import hypot
cat1 = float(input('digite o cateto 1: '))
cat2 = float(input('digite o cateto 2: '))
hip = hypot(cat1, cat2)
print(f'o valor da hipotenusa é de {hip:.2f}')"""

"""from math import hypot
cat1 = float(input('digite o cateto 1: '))
cat2 = float(input('digite o cateto 2: '))
print(f'o valor da hipotenusa é de {hypot(cat1, cat2):.2f}')"""

"""from math import sin, cos, tan, radians
ang = float(input('digite o ângulo desejado: '))
print(f'o cosseno de {ang} vale {cos(radians(ang)):.2f}')
print(f'o seno de {ang} vale {sin(radians(ang)):.2f}')
print(f'a tangente de {ang} vale {tan(radians(ang)):.2f}')"""

"""from random import choice
a1 = str(input('primeiro aluno: '))
a2 = str(input('segundo aluno: '))
a3 = str(input('terceiro aluno: '))
a4 = str(input('quarto aluno: '))
lista = [a1, a2, a3, a4]
print(f'o aluno escolhido foi: {choice(lista)}')"""

"""from random import shuffle
a1 = str(input('primeiro aluno: '))
a2 = str(input('segundo aluno: '))
a3 = str(input('terceiro aluno: '))
a4 = str(input('quarto aluno: '))
ordem = [a1, a2, a3, a4]
shuffle(ordem)
print(f'a ordem de apresentação é {ordem}')"""

"""nome = str(input('digite seu nome completo: ')).strip()
separa = nome.split()
print(f'seu nome em maiúsculas é {nome.upper()}')
print(f'seu nome em minúsculas é {nome.lower()}')
print(f'seu nome tem {(len(nome) - nome.count(' '))} letras')
#print(f'seu primeiro nome tem {nome.find(' ')} letras')
print(f'seu primeiro nome é {separa[0]} e tem {len(separa[0])} letras')"""

"""num = int(input('digite um valor entre 0 e 9999: '))
u = num // 1 % 10
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10
print(f'o valor da unidade é {u}')
print(f'o valor da dezena é {d}')
print(f'o valor da centena é {c}')
print(f'o valor do milhar é {m}')"""

"""nome = str(input('digite o nome da sua cidade: '))
if 'Santo' in nome:
    print('a sua cidade tem santo no nome.')
else:
    print('a sua cidade não tem santo no nome.')"""

"""cid = str(input('digite o nome da sua cidade: ')).strip()
print(cid[:5].upper == 'SANTO')"""

"""nome = str(input('digite o seu nome completo: ')).strip()
print('SILVA' in nome.upper())"""

"""frase = str(input('digite uma frase: ')).strip().lower()
print(f'a letra a aparece {frase.count('a')} vezes.')
print(f'a letra a aparece primeiro na posição {(frase.find('a')+1)}')
print(f'a letra a aparece por último na posição {(frase.rfind('a')+1)}')"""

"""nome = str(input('digite seu nome completo: ')).strip()
n = nome.split()
print(f'o primeiro nome é {n[0]} e o último nome é {n[len(n)-1]}')"""

#numerologia
'''from time import sleep
nome = str(input('Digite seu nome completo para consulta: ')).strip()
print('A análise do seu nome será feita abaixo!')
lt = len(nome) - nome.count(' ')
partes = nome.split()
subtracao = int(lt) - int(len(partes[0]))
n1 = int(subtracao) // 1 % 10
n2 = int(subtracao) // 10 % 10
soma = n1 + n2
sleep(3)
print(f'O número de total de letras do seu nome é {lt}.')
sleep(3)
print(f'O número de letras do seu primeiro nome é {len(partes[0])}.')
sleep(3)
print('Agora vamos subtrair o total de letras pelo número de letras do primeiro nome.')
sleep(3)
print(f'{int(lt)} - {int(len(partes[0]))} = {subtracao}.')
sleep(3)
print(f'A soma dos algarismos {n2} e {n1} é igual a {soma}.')
sleep(3)
if soma == 1:
    print('1 = Mude e abrace novos começos!')
elif soma == 2:
    print('2 = Espere equilíbrio e harmonia!')
elif soma == 3:
    print('3 = Persiga seus sonhos!')
elif soma == 4:
    print('4 = Dê um salto de fé!')
elif soma == 5:
    print('5 = Agradeça ao mundo ao seu redor!')
elif soma == 6:
    print('6 = Livre-se da energia negativa!')
elif soma == 7:
    print('7 = Prepare-se para um despertar espiritual!')
elif soma == 8:
    print('8 = Um sinal de Sucesso!')
elif soma == 9:
    print('9 = Compartilhe sua sabedoria com o mundo!')
sleep(3)
print('Gratidão!!!')'''

"""from random import choice
num = [0, 1, 2, 3, 4, 5]
escolha = choice(num)
palpite = int(input('Tente adivinhar o número escolhido entre 0 e 5: '))
if palpite == escolha:
    print('Parabéns, você acertou!!')
else:
    print('Você errou!!')"""

"""from random import randint
from time import sleep
comp = randint(0, 5)
print('-=-' * 15)
print('Pensei em um número. Tente adivinhar ...')
print('-=-' * 15)
p1 = int(input('Qual o número que eu pensei? '))
print('PROCESSANDO...')
sleep(2)
if p1 == comp:
    print('Parabéns!! Você acertou!!')
else:
    print(f'Ganhei!! Eu pensei no número {comp} e não no número {p1}.')"""

"""vel = int(input('Qual a velocidade que você estava? '))
multa = (vel - 80) * 7
if vel <= 80:
    print('Você está dentro do limite permitido.')
else:
    print('Você ultrapassou o limite permitido.')
    print(f'Sua multa é de R${multa:.2f}.')"""

"""num = int(input('Digite um número para saber se é par ou ímpar: '))
if (num % 2) == 0:
    print(f'O número {num} é par.')
else:
    print(f'O número {num} é ímpar.')"""

"""km = float(input('Qual a distância da sua viagem? '))
preco1 = km * 0.50
preco2 = km * 0.45
if km <= 200:
    print(f'O valor da sua passagem será de R${preco1:.2f}.')
else:
    print(f'O valor da sua passagem será de R${preco2:.2f}.')"""

"""from datetime import date
ano = int(input('Qual ano quer analisar? Coloque 0 para o ano atual: '))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f'O ano {ano} é um ano bissexto.')
else:
    print(f'O ano {ano} não é um ano bissexto.')"""

"""n1 = int(input('Digite um número: '))
n2 = int(input('Digite mais um número: '))
n3 = int(input('Digite outro número: '))
lista = [n1, n2, n3]
lista.sort()
maior = lista[-1]
menor = lista[-3]
print(f'O maior valor é {maior}.')
print(f'E o menor valor é {menor}.')"""

"""s = float(input('Qual o seu salário? '))
s1 = (s * 0.15) + s
s2 = (s * 0.10) + s
if s <= 1250:
    print(f'O seu novo salário com reajuste de 15% é de R${s1:.2f}.')
else:
    print(f'O seu novo salário com reajuste de 10% é de R${s2:.2f}.')"""

"""r1 = float(input('Digite um tamanho qualquer da reta 1: '))
r2 = float(input('Digite um tamanho qualquer da reta 2: '))
r3 = float(input('Digite um tamanho qualquer da reta 3: '))
r = [r1, r2, r3]
r.sort()
if (r[-3] + r[-2]) > r[-1]:
    print('Essas três retas podem formar um triângulo.')
else:
    print('Essas três retas não podem formar um trinângulo.')"""

"""r1 = float(input('Primeiro Segmento: '))
r2 = float(input('Segundo Segmento: '))
r3 = float(input('Terceiro Segmento: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Esses três segmentos podem formar um triângulo.')
else:
    print('Esses três segmentos não podem formar um triângulo.')"""

#mundo 2
"""print('-=-' * 15)
print('\033[1;33mVamos começar a análise do seu empréstimo!!\033[m')
print('-=-' * 15)
casa = float(input('Qual o valor da casa? R$'))
salario = float(input('Qual o valor do seu salário? R$'))
anos = int(input('Em quantos anos você pretende pagar a casa? '))
mensal = casa / (anos * 12)
limite = salario * 0.3
if mensal <= limite:
    print('\033[1;32mParabéns!!! Seu empréstimo foi aprovado!!!\033[m')
    print(f'O valor da sua mensalidade será de R${mensal:.2f}.')
elif mensal > limite:
    print('\033[1;31mInfelizmente seu empréstimo não foi aprovado.\033[m')"""


"""num = int(input('Digite um número inteiro: '))
print('''Escolha uma das bases para conversão:
      [1] converter para Binário
      [2] converter para Octal
      [3] converter para Hexadecimal''')
opcao = int(input('Sua opção: '))
if opcao == 1:
    print(f'{num} convertido para Binário é {bin(num)[2:]}.')
elif opcao == 2:
    print(f'{num} convertido para Octal é {oct(num)[2:]}.')
elif opcao == 3:
    print(f'{num} convertido para Hexadecimal é {hex(num)[2:]}.')
else:
    print('Opção Inválida.')"""

"""n1 = int(input('Digite um valor: '))
n2 = int(input('Digite outro valor: '))
if n1 > n2:
    print('\033[4;36mO primeiro valor é maior.\033[m')
elif n2 > n1:
    print('\033[4;35mO segundo valor é maior.\033[m')
else:
    print('\033[4;34mNão existe valor maior, os dois são iguais.\033[m')"""

"""from datetime import date
from time import sleep
print('-=-' * 15)
print('\033[4;32mPrograma de Alistamento Militar Obragtório.\033[m')
print('-=-' * 15)

nome = str(input('Informe seu nome completo: ')).strip().title()
idade = str(input('Informe sua data de nascimento: ')).strip()
sexo = str(input('Sexo Masculino ou Feminino? ')).strip().title()
nome1 = nome.split()
ano1 = idade.split()
alistamento = int(ano1[-1]) + 18
print('Vamos analizar sua situação e informar sobre seu alistamento!')
print('Processando...')
sleep(3)
ano2 = date.today().year
if  alistamento > ano2 and sexo == 'Masculino':
    print(f'\033[4;33m{nome1[0]}, você ainda não está na idade certa. \nFalta(m) {alistamento - int(ano2)} ano(s) para o alistamento.\033[m')
elif alistamento == ano2 and sexo == 'Masculino':
    print(f'\033[4;35m{nome1[0]}, você deve buscar o alistamento militar esse ano. \nProcure a junta militar mais próxima de você.\033[m')
elif alistamento < ano2 and sexo == 'Masculino':
    print(f'\033[4;31m{nome1[0]}, você passou {int(ano2) - alistamento} anos do seu alistamento militar. \nRegularize sua situação na junta militar mais próxima de você.\033[m')
else:
    print('\033[4;32mMulheres não fazem alistamento militar obrigatório.\033[m')"""

"""print('-=-' * 15)
print('\033[4;36mCalculando a sua média de fim de ano!\033[m')
print('-=-' * 15)

n1 = float(input('Qual a sua primeira nota? '))
n2 = float(input('Qual a sua segunda nota? '))
n3 = float(input('Qual a nota de trabalho? '))
media = float((n1 + n2 + n3) / 3)
if media <= 5.0:
    print(f'\033[4;31mVocê foi REPROVADO!!! \nSua média foi {media:.1f}.\033[m')
elif media > 5.0 and media <= 6.9:
    print(f'\033[4;33mVocê está de Recuperação!!! \nSua média foi {media:.1f}.\033[m')
elif media >= 7.0:
    print(f'\033[4;32mParabéns!!! Você foi APROVADO!!! \nSua média foi {media:.1f}.\033[m')"""

"""from datetime import date
print('-=-' * 15)
print('\033[4;36m1° Campeonato de Natação CBN!!!\033[m')
print('-=-' * 15)

print('Vamos saber a sua categoria.')
nome = str(input('Informe seu nome completo: ')).strip().title()
ano = int(input('Informe seu ano de nascimento: '))
sexo = str(input('Sexo Masculino ou Feminino? ')).strip().title()
nome1 = nome.split()
ano0 = date.today().year
if ano0 - ano <= 9 and sexo == 'Masculino':
    print(f'{nome}, você fará parte da categoria \033[1;36mMIRIM MASCULINO!!!\033[m')
elif ano0 - ano <= 9 and sexo == 'Feminino':
    print(f'{nome}, você fará parte da categoria \033[1;36mMIRIM FEMININO!!!\033[m')
elif ano0 - ano <= 14 and sexo == 'Masculino':
    print(f'{nome} você fará parte da categoria \033[1;34mINFANTIL MASCULINO!!!\033[m')
elif ano0 - ano <= 14 and sexo == 'Feminino':
    print(f'{nome} você fará parte da categoria \033[1;34mINFANTIL FEMININO!!!\033[m')
elif ano0 - ano <= 19 and sexo == 'Masculino':
    print(f'{nome} você fará parte da categoria \033[1;32mJÚNIOR MASCULINO!!!\033[m')
elif ano0 - ano <= 19 and sexo == 'Feminino':
    print(f'{nome} você fará parte da categoria \033[1;32mJÚNIOR FEMININO!!!\033[m')
elif ano0 - ano <= 25 and sexo == 'Masculino':
    print(f'{nome.split(' ', 2)} você fará parte da categoria \033[1;33mSÊNIOR MASCULINO!!!\033[m')
elif ano0 - ano <= 25 and sexo == 'Feminino':
    print(f'{nome} você fará parte da categoria \033[1;33mSÊNIOR FEMININO!!!\033[m')
elif ano0 - ano > 25 and sexo == 'Masculino':
    print(f'{nome} você fará parte da categoria \033[1;31mMASTER MASCULINO!!!\033[m')
else:
    print(f'{nome} você fará parte da categoria \033[1;31mMASTER FEMININO!!!\033[m')
print('Boa Sorte!!!')"""

"""print('-=-' * 12)
print('Vamos analisar triângulos!!')
print('-=-' * 12)
r1 = float(input('Primeiro Segmento: '))
r2 = float(input('Segundo Segmento: '))
r3 = float(input('Terceiro Segmento: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Esses três segmentos podem formar um triângulo.')
    if r1 == r2 == r3:
        print('E esse triângulo é Equilátero.')
    elif r1 == r2 or r1 == r3:
        print('E esse triângulo é Isóceles.')
    elif r1 != r2 != r3 != r1:
        print('E esse triângulo é Escaleno.')
else:
    print('Esses três segmentos não podem formar um triângulo.')"""

"""from time import sleep
print('-=-' * 15)
print('\033[4;34mVamos calcular e classificar seu IMC!!\033[m')
print('-=-' * 15)

altura = float(input('Qual a sua altura? '))
peso = float(input('Qual o seu peso? '))
imc = peso / (altura ** 2)
print('Agora vamos calcular e classificar seu IMC!')
print('Calculando...')
sleep(3)
if imc <= 18.5:
    print(f'Seu IMC é {imc:.2f}. Você está abaixo do peso ideal.')
elif imc > 18.5 and imc <= 25:
    print(f'Seu IMC é {imc:.2f}. Você está dentro da faixa de peso ideal.')
elif imc > 25 and imc <= 30:
    print(f'Seu IMC é {imc:.2f}. Você está na faixa de sobrepeso.')
elif imc > 30 and imc <= 40:
    print(f'Seu IMC é {imc:.2f}. Você está na faixa de obesidade.')
else:
    print(f'Seu IMC é {imc:.2f}. Você está na faixa de obesidade mórbida.')"""

"""from time import sleep
print('-=-' * 10)
print('FORMAS DE PAGAMENTO!')
print('-=-' * 10)

msg = str('Qual será a forma de pagamento?')
valor = float(input('Valor do produto: '))
forma = str(input('Dinheiro \n1x Cartão \n2x Cartão \nOu 3x Cartão \nR: ')).strip()
dinheiro = valor - (valor * 0.1)
cartao1x = valor - (valor * 0.05)
cartao2x = valor
cartao3x = valor + (valor * 0.2)
print('Calculando seu pagamento!')
sleep(2)
if forma == 'dinheiro':
    print(f'O valor a ser pago seré de {dinheiro:.2f}.')
elif forma == '1x cartão':
    print(f'O valor a ser pago será de {cartao1x:.2f} em parcela única.')
elif forma == '2x cartão':
    print(f'O valor a ser pago será de {cartao2x:.2f} em 2 parcelas de {(cartao2x / 2):.2f}.')
elif forma == '3x cartão':
    print(f'O valor a ser pago será de {cartao3x:.2f} em 3 parcelas de {(cartao3x / 3):.2f}.')"""

"""from time import sleep
print('{:=^40}'.format(' Lojas Ferreira '))
preco = float(input('Preço total a ser pago: R$'))
print('''Formas de pagamento:
      [1] Dinheiro
      [2] 1x no Cartão
      [3] 2x no Cartão
      [4] 3x no Cartão''')
opcao = int(input('Escolha uma opção: '))
print('Calculando seu pagamento!')
sleep(2)
if opcao == 1:
    print(f'O valor a ser pago seré de {preco - (preco * 0.1):.2f}.')
elif opcao == 2:
    print(f'O valor a ser pago será de {preco - (preco * 0.05):.2f} em parcela única.')
elif opcao == 3:
    print(f'O valor a ser pago será de {preco:.2f} em 2 parcelas de {preco / 2:.2f}.')
elif opcao == 4:
    print(f'O valor a ser pago será de {preco + (preco * 0.2):.2f} em 3 parcelas de {(preco + (preco * 0.2)) / 3:.2f}.')"""

"""from time import sleep
from random import randint
itens = ('Pedra', 'Papel', 'Tesoura')
comp = randint(0, 2)
print('''Suas opções:
      [1] Pedra
      [2] Papel
      [3] Tesoura''')
jgdr = int(input('Qual é a sua jogada? '))
print('Jo')
sleep(1)
print('Ken')
sleep(1)
print('PO!!!')
sleep(0.5)
print('-=-' * 10)
print(f'O computador jogou {itens[comp]}.')
print(f'Sua jogada foi {itens[jgdr - 1]}.')
print('-=-' * 10)
if comp == 0:
    if jgdr == 1:
        print('Empate.')
    elif jgdr == 2:
        print('Jogador Vence.')
    elif jgdr == 3:
        print('Computador Vence.')
    else:
        print('Opção Inválida.')
elif comp == 1:
    if jgdr == 1:
        print('Computador Vence.')
    elif jgdr == 2:
        print('Empate.')
    elif jgdr == 3:
        print('Jogador Vence.')
    else:
        print('Opção Inválida.')
elif comp == 2:
    if jgdr == 1:
        print('Jogador Vence.')
    elif jgdr == 2:
        print('Computador Vence.')
    elif jgdr == 3:
        print('Empate.')
    else:
        print('Opção Inválida.')"""

"""from time import sleep
for c in range(10, 0, -1):
    print(c)
    sleep(1)
print('Feliz Ano Novo!!!')"""

"""for c in range(1, 51):
    if c % 2 == 0:
        print(c)"""

"""for c in range(2, 51, 2):
    print(c)"""

"""s = 0
cn = 0
for c in range(1, 501, 2):
    if c % 3 == 0:
        cn += 1
        s += c
print(f'o somatório dos {cn} valores é {s}')"""

"""k = int(input('Digite um número para ver sua taboada: '))
for i in range(1, 11):
    print(f'{k} x {i:1} = {k * i}')
print(f'Esta é a taboada do número {k}.')"""

"""s = 0
for c in range(0, 5):
    n = int(input('Digite um número: '))
    if n % 2 == 0:
        s += n
print(f'o somatório dos pares é {s}')"""

"""n0 = int(input('digite um número inicial da PA: '))
n1 = int(input('digite a razão da PA: '))
n2 = n0 + (10 - 1) * n1
for c in range(n0, n2 + n1, n1):
    print(c, end=' ')"""

"""n0 = int(input('digite um número: '))
if n0 > 1:
    for x in range(2, n0):
        if n0 % x == 0:
            print('não é primo')
            break
    else:
        print('é primo')
else:
    print('número negativo ou igual a 1 são inválidos')"""

"""n0 = int(input('Digite um número: '))
    t = 0
    for c in range(1, n0 + 1):
        if n0 % c == 0:
            print(f'\033[33m', end=' ')
            t += 1
        else:
            print(f'\033[31m', end=' ')
        print(f'{c}', end=' ')
    print(f'\n\033[m O número {n0} foi divisível {t} vezes.')
    if t == 2:
        print(f'E por isso o número {n0} é primo.')
    else:
        print(f'E por isso o número {n0} não é primo.')"""


"""frs = str(input('Digite uma frase: ')).strip().upper()
plvr = frs.split()
join = ''.join(plvr)
inverso = ''
for letra in range(len(join) - 1, -1, -1):
    inverso += join[letra]
print(f'O inverso de {frs} é {inverso}.')
if inverso == join:
    print('Temos um palíndromo.')
else:
    print('Não temos um palíndromo.')"""

"""frs = str(input('Digite uma frase: ')).strip().upper()
plvr = frs.split()
join = ''.join(plvr)
inverso = ''
inverso = join[::-1]
print(f'O inverso de {frs} é {inverso}.')
if inverso == join:
    print('Temos um palíndromo.')
else:
    print('Não temos um palíndromo.')"""

"""from datetime import date
atual = date.today().year
totmaior = 0
totmenor = 0
for pess in range(1, 8):
    nasc = int(input(f'Em que ano a {pess}ª pessoa nasceu? '))
    idade = atual - nasc
    if idade >= 21:
        totmaior += 1
    else:
        totmenor += 1
print(f'Ao todo tivemos {totmaior} pessoas maiores de idade.\nE tivemos {totmenor} pessoas menores de idade.')"""

"""maior = 0
menor = 0
for p in range(1, 6):
    peso = float(input(f'Qual o peso da {p}ª pessoa? '))
    if p == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print(f'O maior peso lido foi de {maior}Kg.')
print(f'E o menor peso lido foi de {menor}Kg.')"""

"""idadetotal = 0
media = 0
velho = 0
nomevelho = ''
novas = 0
for p in range(1,5):
    print('{:=^20}'.format(f' {p}ª pessoa '))
    nome = str(input('Nome: ')).strip().title()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).strip()
    idadetotal += idade
    if p == 1 and sexo in 'Mm':
        velho = idade
        nomevelho = nome
    if idade > velho and sexo in 'Mm':
        velho = idade
        nomevelho = nome
    if idade < 20 and sexo in 'Ff':
        novas += 1
media = idadetotal / 4
print(f'A média de idade do grupo é de {media:.1f} anos.')
print(f'O homem mais velho tem {velho} anos de idade e se chama {nomevelho}.')
print(f'E há {novas} mulheres com menos de 20 anos')"""


"""sexo = str(input('Escreva seu sexo [M/F]: ')).strip().upper()[0]
while sexo not in 'MmFf':
    sexo = str(input('Dados inválidos. Por favor, informe seu sexo: ')).strip().upper()[0]
print(f'Sexo {sexo} registrado com sucesso!')"""

"""from random import randint
comp = randint(0, 10)
palpite = 0
print('Sou seu computador. \nAcabei de pensar em um número entre 0 e 10. \nEm quantos palpites você consegue adivinhar?')
n = int(input('Escolha número entre 0 e 10: '))
while n != comp:
    n = int(input('Você errou. Tente Novamente: '))
    palpite += 1
else:
    print(f'Você acertou!!! E fez em {palpite} tentativas.')"""

"""from random import randint
comp = randint(1, 20)
print('Sou seu computador. \nAcabei de pensar em um número entre 1 e 20. \nEm quantos palpites você consegue adivinhar?')
acertou = False
palpite = 0
while not acertou:
    jgdr = int(input('Qual o seu palpite? '))
    palpite += 1
    if jgdr == comp:
        acertou = True
    else:
        if jgdr < comp:
            print('Mais... Tente mais uma vez.')
        elif jgdr > comp:
            print('Menos... Tente mais uma vez.')
print(f'Acertou!! Você conseguiu com {palpite} tentativas.')"""

"""from time import sleep
valor = 0
while valor != 5:
    n1 = int(input('Primeiro valor: '))
    n2 = int(input('Segundo valor: '))
    while True:
        print('=-=' * 10)
        print('''[1] Somar
[2] Multiplicar
[3] Maior
[4] Novos Números
[5] Sair''')
        valor = int(input('>>>>> Qual a sua opção? '))
        if valor == 1:
            print('=-=' * 10)
            print(f'A soma de {n1} + {n2} = {n1 + n2}')
        elif valor == 2:
            print('=-=' * 10)
            print(f'A multiplicação de {n1} x {n2} = {n1 * n2}')
        elif valor == 3:
            if n1 > n2:
                print('=-=' * 10)
                print(f'Entre {n1} e {n2}, o maior é {n1}')
            else:
                print('=-=' * 10)
                print(f'Entre {n1} e {n2}, o maior é {n2}')
        elif valor == 4:
            print('=-=' * 10)
            print('Informe os números novamente.')
            n1 = int(input('Primeiro valor: '))
            n2 = int(input('Segundo valor: '))
        elif valor == 5:
            print('=-=' * 10)
            print('Finalizando...')
            sleep(1)
            break
        else:
            print('=-=' * 10)
            print('Opção Inválida.')
        sleep(1)
print('Programa Encerrado.')"""


'''def fatorial(n):
    resultado = 1
    i = 1
    while i <= n:
        resultado *= i
        i += 1
    return resultado
f = []
num = int(input('Digite um número para saber seu fatorial: '))
for x in range(1, num + 1):
    f.append(x)
print(f'O fatorial de {num} é:')
print(f'{num}! = {(' x '.join(map(str, f[::-1])))} = {fatorial(num)}')'''

'''from math import factorial
n = int(input('Digite um número para saber seu fatorial: '))
f = factorial(n)
print(f'O fatorial de {n} é {f}.')'''

'''n = int(input('Digite um número para saber seu fatorial: '))
f = 1
print(f'Calculando fatorial de {n}! = ', end='')
while n > 0:
    print(f'{n}', end='')
    print('x' if n > 1 else ' = ', end='')
    f *= n
    n -= 1
print(f'{f}')'''

'''print('Gerador de PA')
print('-=' * 10)
n1 = int(input('Primeiro termo: '))
n2 = int(input('Razão da PA: '))
for x in range(n1, (n2*10) + 2, n2):
    print(x, end='')
    print(' > ' if x <= (n2*10) + 2 else '=', end='')
print('Fim', end='')'''

'''print('Gerador de PA')
print('-=' * 10)
n1 = int(input('Primeiro termo: '))
n2 = int(input('Razão da PA: '))
termo = n1
cont = 1
while cont <= 10:
    print(f'{termo} > ', end='')
    termo += n2
    cont += 1
print('Fim')'''

'''print('Gerador de PA')
print('-=' * 10)
n1 = int(input('Primeiro termo: '))
n2 = int(input('Razão da PA: '))
termo = n1
cont = 1
total = 0
mais = 10
while mais != 0:
    total += mais
    while cont <= total:
        print(f'{termo} > ', end='')
        termo += n2
        cont += 1
    print('Pausa')
    mais = int(input('Quantor termos a mais você quer? '))
print(f'Progressão finalizada com {total} termos mostrados.')'''

'''n0 = int(input('Quantos termos de Fibonacci você quer? '))
n1 = 0
n2 = 1
cont = 3
print(f'{n1} > {n2} >', end='')
while cont <= n0:
    n3 = n1 + n2
    print(f' > {n3}', end='')
    n1 = n2
    n2 = n3
    cont += 1
print(' > Fim', end='')'''

'''lista = []
a = 999
n = 0
while n != a:
    n = int(input(f'Digite um número ({a} para parar): '))
    lista.append(n)
print(sum(lista) - 999)'''

'''n = cont = soma = 0
n = int(input('Digite um número (999 para parar): '))
while n != 999:
    soma += n
    cont += 1
    n = int(input('Digite um número (999 para parar): '))
print(f'Você digitou {cont} algarismos, e a soma é {soma}.')'''

'''lista = []
r = 'Ss'
while r in 'Ss':
    n = int(input('Digite um número: '))
    lista.append(n)
    r = str(input('Quer continuar [S/N]: ')).strip().upper()[0]
lista.sort()
maior = lista[-1]
menor = lista[0]
print(f'Você digitou {len(lista)} números.')
print(f'A média entre eles é de {sum(lista) / len(lista):.2f}.')
print(f'O maior valor é {maior}. E o menor valor é {menor}.')'''

'''r = 'S'
soma = quant = media = maior = menor = 0
while r in 'Ss':
    n = int(input('Digite um número: '))
    soma += n
    quant += 1
    if quant == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    r = str(input('Quer continuar [S/N]? ')).upper().strip()[0]
media = soma / quant
print(f'Você digitou {quant} números e a média foi {media}.')
print(f'O maior valor foi {maior} e o menor valor foi {menor}.')'''

'''lista = []
while True:
    n = int(input('Digite um número (999 para encerrar): '))
    if n == 999:
        break
    lista.append(n)
print(f'Você digitou {len(lista)} números e a soma deles é {sum(lista)}.')'''

'''n = 0
while True:
    n = int(input('Qual taboada você quer ver? (Digite um número negativo para encerrar) '))
    for x in range(1, 11):
        if n > 0:
            print(f'{n} x {x:1} = {n * x}')
    if n < 0:
        print('Programa encerrado.')
        break'''

'''from random import randint
t = 0
n = 0
while True:
    comp = randint(0, 10)
    n = int(input('Diga um valor: '))
    r = str(input('Par ou Ímpar [P/I]: ')).strip().upper()[0]
    if (n + comp) % 2 == 0 and r == 'P':
        print(f'Eu joguei {comp} e você jogou {n}. O total deu {n + comp}. Deu Par.')
        print('Você ganhou!! Vamos mais uma.')
        t += 1
    if (n + comp) % 2 == 1 and r == 'I':
        print(f'Eu joguei {comp} e você jogou {n}. O total deu {n + comp}. Deu Ímpar.')
        print('Você ganhou!! Vamos mais uma.')
        t += 1
    else:
        if (n + comp) % 2 == 1 and r == 'P':
            print(f'Eu joguei {comp} e você jogou {n}. O total deu {n + comp}. Deu Ímpar.')
            print('Você Perdeu!!')
            break
        if (n + comp) % 2 == 0 and r == 'I':
            print(f'Eu joguei {comp} e você jogou {n}. O total deu {n + comp}. Deu Par.')
            print('Você Perdeu!!')
            break
print(f'Você ganhou {t} vezes consecutivas.')'''

'''adt = hm = m20 = 0
while True:
    while True:
        try:
            idade = int(input('Qual a sua idade? '))
            if idade >= 0:
                break
            print('Idade negativa inválida.')
        except ValueError:
            print('Digite apenas números.')
    while True:
        sexo = str(input('Qual o seu sexo? [M/F] ')).strip()
        if len(sexo) > 0:
            sexo = sexo[0]
            if sexo in 'MmFf' and len(sexo) == 1:
                break
        print('Error! Digite apenas M ou F.')
    if idade >= 18:
        adt += 1
    if sexo in 'Mm':
        hm += 1
    if idade < 20 and sexo in 'Ff':
        m20 += 1
    while True:
        r = str(input('Deseja fazer outro cadastro? [S/N] ')).strip()
        if len(r) > 0:
            r = r[0]
            if r in 'SsNn' and len(r) == 1:
                break
            print('Opção Inválida.')
    if r in 'Nn':
        print('Programa Encerrado.')
        print('Obrigado pela atenção.')
        break
print(f'Há {adt} pessoa(s) maiores de idade.')
print(f'Há {hm} homem(ns).')
print(f'Há {m20} mulher(es) com menos de 20 anos.')'''

'''total = []
p1000 = []
nomebarato = []
precobarato = []
while True:
    while True:
        nome = str(input('Qual o nome do produto? ')).strip().title()
        if nome == '':
            print('Erro! Tente Novamente')
        elif not any(caractere.isalpha() for caractere in nome):
            print('Nome Inválido. Tente Novamente.')
        else:
            break
    while True:
        try:
            preco = float(input('Qual o preço? R$'))
            if preco >= 0:
                break
            print('Opção Inválida.')
        except ValueError:
            print('Digite apenas números.')
    if preco >= 1000:
        total.append(preco)
        p1000.append(preco)
    elif preco < 1000:
        total.append(preco)
        nomebarato.append(nome)
        precobarato.append(preco)
    while True:
        r = str(input('Deseja continuar? [S/N] ')).strip()
        if len(r) > 0:
            r = r[0]
            if r in 'SsNn' and len(r) == 1:
                break
            print('Opção Inválida.')
    if r in 'Nn':
        print('Caixa Encerrado.')
        break
print(f'O total da compra foi de R${sum(total):.2f}.')
print(f'Há {len(p1000)} produto(s) acima de R$1000.00.')
if len(nomebarato) > 0:
    barato = list(zip(nomebarato, precobarato))
    barato.sort(key=lambda par: par[1])
    n, p = barato[0]
    print(f'O produto mais barato foi o(a) {n} que custa R${p:.2f}.')
else:
    print('Não há produtos abaixo de R$1000.00.')'''

'''total = totmil = menor = cont = 0
barato = ''
while True:
    produto = str(input('Nome do produto: '))
    preço = float(input('Preço: R$'))
    cont += 1
    total += preço
    if preço > 1000:
        totmil += 1
    if cont == 1 or preço < menor:
        menor = preço
        barato = produto
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if resp == 'N':
        break
print('{:-^40}'.format(' Fim do Programa '))
print(f'O total da compra foi R${total:.2f}.')
print(f'Temos {totmil} produto(s) custsando mais de R$1000.00.')
print(f'O produto mais barato foi {barato} que custa R${menor:.2f}.')'''

'''print('=' * 30)
print('{:^30}'.format('Banco GFS'))
print('=' * 30)
valor = int(input('Quanto você quer sacar? R$'))
total = valor
céd = 100
totcéd = 0
while True:
    if total >= céd:
        total -= céd
        totcéd += 1
    else:
        if totcéd > 0:
            print(f'Total de {totcéd} de R${céd}.')
        if céd == 100:
            céd = 50
        elif céd == 50:
            céd = 20
        elif céd == 20:
            céd = 10
        elif céd == 10:
            céd = 5
        elif céd == 5:
            céd = 2
        elif céd == 2:
            céd = 1
        totcéd = 0
        if total == 0:
            break
print('=' * 30)
print('Obrigado e volte sempre. Tenha um bom dia!!')'''

'''cédulas = [200, 100, 50, 20, 10, 5, 2]
LIMITE = 3000
while True:
    try:
        valor = int(input('Qual valor deseja sacar? (Máximo de R$3000,00) R$'))
        if valor == 0 or valor < 0:
            print('Valor não pode ser retirado!')
            continue
        if valor > LIMITE:
            print('Valor informado excede o limite deste Caixa Eletrônico.')
            continue
        break
    except ValueError:
        print('Valor Inválido.')
print(f'Para sacar R${valor},00:')
for cédula in cédulas:
    if valor >= cédula:
        quantidade = valor // cédula
        valor = valor % cédula
        print(f'{quantidade} cédula(s) de R${cédula},00.')
if valor != 0:
    print(f'Atenção! R${valor},00 não pode ser sacado. Não há cédulas de R$1,00')'''

#mundo 3
'''números = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 
           'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 
           'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 
           'dezenove', 'vinte')
while True:
    while True:
        try:
            n = int(input('Digite um número entre 0 e 20: '))
            if n < 0 or n > 20:
                print('Número inválido.')
            if 0 <= n <= 20:
                for i in range(0, len(números)):
                    if i == n:
                        print(f'Você digitou o número {números[n]}.')
                break
        except ValueError:
            print('Ação inválida.')
    while True:
        resp = str(input('Deseja continuar? [S/N] ')).strip().upper()
        if len(resp) > 0 and resp[0] in 'SN':
            break
        print('Opção inválida.')
    if resp[0] == 'N':
        break'''

'''times2026fev = ('Palmeiras', 'São Paulo', 'Fluminense', 'Bahia', 
         'Corinthians', 'Athletico Paranaense', 'Red Bull Bragantino', 'Chapecoense', 
         'Mirassol', 'Coritiba', 'Flamengo', 'Botafogo', 
         'Grêmio', 'Vitória', 'Atlético Mineiro', 'Remo', 
         'Santos', 'Vasco da Gama', 'Internacional', 'Cruzeiro')

print('=' * 50)
print(f'Os times do brasileirão 2026 são: {times2026fev}')
print('=' * 50)
print(f'Os 4 primeiros são: {times2026fev[0:4]}')
print('=' * 50)
print(f'Os 4 últimos são: {times2026fev[-4:]}')
print('=' * 50)
print(f'Time em ordem alfabética: {sorted(times2026fev)}')
print('=' * 50)
for pos, nome in enumerate(times2026fev):
    if nome == 'Chapecoense':
        print(f'O {nome} está na {pos + 1}ª posição.')'''

'''from random import randint
números = ()
for x in range(0, 5):
    while True:
        num = randint(1, 10)
        if num not in números:
            números += (num, )
            break
print(f'Os números sorteados foram: {números}')
print(f'O maior valor foi: {max(números)}')
print(f'O menor valor foi: {min(números)}')'''

'''n = ()
for x in range(1, 5):
    while True:
        try:
            num = int(input(f'Digite o {x}º valor: '))
            if num >= 0:
                n += (num, )
                break
        except ValueError:
            continue
print(f'O valor 9 apareceu {n.count(9)} vez(es).')
if 3 in n:
    print(f'O valor 3 aparece primeiro na posição {n.index(3) + 1}.')
else:
    print('O valor 3 não foi digitado.')
print(f'O(s) valor(es) par(es) digitado(s) foi(ram): ', end='')
for num in n:
    if num % 2 == 0:
        print(num, end=', ')'''

'''listagem = ('Lápis', 1.75,
            'Borracha', 2,
            'Caderno', 15.90,
            'EStojo', 25,
            'Transferidor', 4.20,
            'Mochila', 120.32,
            'Canetas', 22.30,
            'Livro', 34.90)
for pos in range(0, len(listagem)):
    if pos % 2 == 0:
        print(f'{listagem[pos]:.<20}', end='')
    else:
        print(f'R${listagem[pos]:.2f}')'''

'''palavras = ('aprender', 'programar', 'linguagem', 
            'python', 'curso', 'gratis', 'estudar', 
            'praticar', 'trabalhar', 'mercado', 
            'programador', 'futuro')
for p in palavras:
    print(f'\nNa palavra {p.upper()} temos', end=' ')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end=' ')'''

'''números = []
for x in range(0, 5):
    while True:
        try:
            n = int(input(f'Digite um valor para a posição {x}: '))
            if n >= 0:
                números.append(n)
                break
        except ValueError:
            print('Digite apenas números.')
maior = max(números)
menor = min(números)
posmaior = [i for i, v in enumerate(números) if v == maior]
posmenor = [i for i, v in enumerate(números) if v == menor]
print(f'Você digitou os valores: {', '.join(map(str, números))}')
print(f'O maior número foi {max(números)} na posição {', '.join(map(str, posmaior))}')
print(f'O menor número foi {min(números)} na posição {', '.join(map(str, posmenor))}')'''

'''listanum = []
mai = men = 0
for c in range(0, 5):
    listanum.append(int(input(f'Digite um valor para a posição {c}: ')))
    if c == 0:
        mai = men = listanum[c]
    else:
        if listanum[c] > mai:
            mai = listanum[c]
        if listanum[c] < men:
            men = listanum[c]
print(f'Você digitou os valores {listanum}')
print(f'O maior valor digitado foi {mai} na(s) posição(ções): ', end='')
for i, v in enumerate(listanum):
    if v == mai:
        print(f'{i}.. ',  end='')
print()
print(f'O menor valor digitado foi {men} na(s) posição(ções): ', end='')
for i, v in enumerate(listanum):
    if v == men:
        print(f'{i}.. ', end='')
print()'''


'''valores = []
while True:
    while True:
        try:
            n = int(input('Digite um valor: '))
            if n < 0:
                print('Valores negativos são inválidos.')
            elif n >= 0 and n not in valores:
                valores.append(n)
                print('Valor adicionado com sucesso!')
                break
            else:
                print('Valor duplicado. Tente novamente.')
        except ValueError:
            print('Operação Inválida.')
    while True:
        r = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
        if len(r) > 0 and r in 'SN':
            break
        else:
            print('Operação Inválida.')
    if r == 'N':
        break
print(f'Você digitou os valores: {', '.join(map(str, sorted(valores)))}')'''

'''valores = []
while True:
    while True:
        try:
            n = int(input('Digite um valor: '))
            if n < 0:
                print('Valores negativos são inválidos.')
            elif n >= 0 and n not in valores:
                valores.append(n)
                valores.sort()
                print(f'Valor adicionado com sucesso na posição {valores.index(n)}.')
                break
            else:
                print('Valor duplicado. Tente novamente.')
        except ValueError:
            print('Operação Inválida.')
    while True:
        r = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
        if len(r) > 0 and r in 'SN':
            break
        else:
            print('Operação Inválida.')
    if r == 'N':
        break
print(f'Você digitou os valores: {', '.join(map(str, sorted(valores)))}')'''

'''lista = []
for c in range(0, 5):
    while True:
        try:
            n = int(input('Digite um valor: '))
            if n < 0:
                print('Valores negativos são inválidos.')
            elif n >= 0 and n not in lista:
                if c == 0 or n > lista[-1]:
                    lista.append(n)
                    print('Valor adicionado ao final da lista.')
                    break
                else:
                    pos = 0
                    while pos < len(lista):
                        if n <= lista[pos]:
                            lista.insert(pos, n)
                            print(f'Valor adicionado na posição {pos}.')
                            break
                        pos += 1
                    break
            else:
                print('Valor duplicado. Tente novamente.')
        except ValueError:
            print('Operação Inválida.')
    while True:
        r = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
        if len(r) > 0 and r in 'SN':
            break
        else:
            print('Operação Inválida.')
    if r == 'N':
        break
print(f'Você digitou os valores: {', '.join(map(str, lista))}')'''

'''valores = []
while True:
    while True:
        try:
            n = int(input('Digite um valor: '))
            if n < 0:
                print('Valores negativos são inválidos.')
            elif n >= 0 and n not in valores:
                valores.append(n)
                print('Valor adicionado com sucesso!')
                break
            else:
                print('Valor duplicado. Tente novamente.')
        except ValueError:
            print('Operação Inválida.')
    while True:
        r = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
        if len(r) > 0 and r in 'SN':
            break
        else:
            print('Operação Inválida.')
    if r == 'N':
        break
valores.sort(reverse=True)
print(f'Você digitou {len(valores)} elementos.')
print(f'Os valores, em ordem decrescente, são: {', '.join(map(str, valores))}')
if 5 not in valores:
    print('O valor 5 não está na lista.')
else:
    print('O valor 5 está na lista.')'''

'''valores = []
while True:
    while True:
        try:
            n = int(input('Digite um valor: '))
            if n < 0:
                print('Valores negativos são inválidos.')
            elif n >= 0 and n not in valores:
                valores.append(n)
                print('Valor adicionado com sucesso!')
                break
            else:
                print('Valor duplicado. Tente novamente.')
        except ValueError:
            print('Operação Inválida.')
    while True:
        r = str(input('Deseja continuar? [S/N] ')).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            break
        else:
            print('Operação Inválida.')
    if r == 'N':
        break
print(f'A lista completa com os valores é: {', '.join(map(str, valores))}')
pares = []
impares = []
for c in valores:
    if c % 2 == 0:
        pares.append(c)
    else:
        impares.append(c)
print(f'A lista dos pares é: {', '.join(map(str, pares))}')
print(f'A lista dos ímpares é: {', '.join(map(str, impares))}')'''

'''exp = str(input('Digite uma expressão: ')).strip()
pilha = []
for símb in exp:
    if símb == '(':
        pilha.append('(')
    elif símb == ')':
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(')')
            break
if len(pilha) == 0:
    print('Sua expressão está correta.')
else:
    print('Sua expressão está errada.')'''

'''while True:
    while True:
        exp = str(input('Digite uma expressão: ')).strip()
        if not any(c.isalpha() for c in exp):
            print('Operação Inválida.')
            continue
        elif exp.count('(') == 0 and exp.count(')') == 0:
            print('Operação Inválida.')
            continue
        else:
            break
    if exp.count('(') == exp.count(')'):
        print('Sua expressão está correta.')
        break
    else:
        print('Sua expressão está errada.')
        break'''

'''galera = []
dados = []
maior = menor = 0
while True:
    while True:
        nome = str(input('Nome: ')).strip().title()
        if nome == '':
            print('Erro! Tente Novamente.')
        elif any(c.isdigit() for c in nome):
            print('Erro! Tente Novamente.')
        else:
            print('Nome Cadastrado.')
            dados.append(nome)
            break
    while True:
        try:
            peso = float(input('Peso: '))
            if peso <= 0:
                print('Erro! Tente Novamente.')
            else:
                print('Peso Cadastrado.')
                dados.append(peso)
                if len(galera) == 0:
                    maior = menor = dados[1]
                else:
                    if dados[1] > maior:
                        maior = dados[1]
                    elif dados[1] < menor:
                        menor = dados[1]
                break
        except ValueError:
            print('Erro! Tente Novamente.')
    while True:
        r = str(input("Deseja continuar? [S/N] ")).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            galera.append(dados[:])
            dados.clear()
            break
        else:
            print('Operação Inválida.')
    if r == 'N':
        break
print()
print(f'Ao todo, você cadastrou {len(galera)} pessoas.')
print(f'O maior peso foi de {maior}kg: ', end='')
for p in galera:
    if p[1] == maior:
        print(f'{p[0]}', end=', ')
print()
print(f'O menor peso foi de {menor}kg: ', end='')
for p in galera:
    if p[1] == menor:
        print(f'{p[0]}', end=', ')
print()'''

'''números = [[], []]
for n in range(1, 8):
    while True:
        try:
            n = int(input(f'Digite o {n}º valor: '))
            if n < 0:
                print('Operação Inválida.')
            else:
                if n % 2 == 0:
                    números[0].append(n)
                elif n % 2 == 1:
                    números[1].append(n)
                break
        except ValueError:
            print('Operação Inválida.')
números[0].sort()
números[1].sort()
print(f'Os números pares foram: {', '.join(map(str, números[0]))}')
print(f'Os números ímpares foram: {', '.join(map(str, números[1]))}')'''

'''matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for l in range(0, 3):
    for c in range(0, 3):
        while True:
            try:
                matriz[l][c] = int(input(f'Digite um valor para a posição {l, c}: '))
                if matriz[l][c] < 0:
                    print('Operação Inválida.')
                else:
                    break
            except ValueError:
                print('Operação Inválida.')
for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz[l][c]:^5}]', end='')
    print()'''


'''matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
spar = mai = scol = 0
for l in range(0, 3):
    for c in range(0, 3):
        while True:
            try:
                matriz[l][c] = int(input(f'Digite um valor para a posição {l, c}: '))
                if matriz[l][c] < 0:
                    print('Operação Inválida.')
                else:
                    break
            except ValueError:
                print('Operação Inválida.')
print('-=' * 30)
for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz[l][c]:^5}]', end='')
        if matriz[l][c] % 2 == 0:
            spar += matriz[l][c]
    print()
print('-=' * 30)
print(f'A soma dos valores pares é: {spar}')
for l in range(0, 3):
    scol += matriz[l][2]
print(f'A soma dos valores da terceira coluna é: {scol}')
for c in range(0, 3):
    if c == 0 or matriz[1][c] > mai:
        mai = matriz[1][c]
print(f'O maior valor da segunda linha é: {mai}')'''

'''from random import randint
from time import sleep
n = []
jogos = []
while True:
    try:
        x = int(input('Quantos jogos você quer que eu sorteie? '))
        if x <= 0:
            print('Operação Inválida.')
        else:
            break
    except ValueError:
        print('Operação Inválida.')
for x in range(1, x + 1):
    for i in range(0, 6):
        while True:
            num = randint(0, 60)
            if num not in jogos:
                jogos.append(num)
                jogos.sort()
                break
    print(f'Jogo {x}: {jogos}')
    sleep(1)
    n.append(jogos[:])
    jogos.clear()'''

'''ficha = []
while True:
    while True:
        nome = str(input('Nome do aluno: ')).strip().title()
        if nome == '':
            print('Operação Inválida.')
        elif any(c.isdigit() for c in nome):
            print('Operação Inválida.')
        else:
            print('Aluno(a) Cadastrado(a).')
            break
    while True:
        try:
            nota1 = float(input('Nota 1: '))
            if nota1 < 0:
                print('Operação Inválida.')
            else:
                print('Nota Cadastrada.')
                break
        except ValueError:
            print('Operação Inválida.')
    while True:
        try:
            nota2 = float(input('Nota 2: '))
            if nota2 < 0:
                print('Operação Inválida.')
            else:
                print('Nota Cadastrada.')
                break
        except ValueError:
            print('Operação Inválida.')
    while True:
        try:
            nota3 = float(input('Nota 3: '))
            if nota3 < 0:
                print('Operação Inválida.')
            else:
                print('Nota Cadastrada.')
                break
        except ValueError:
            print('Operação Inválida.')
    media = (nota1 + nota2 + nota3) / 3
    ficha.append([nome, [nota1, nota2, nota3], media])
    while True:
        r = str(input('Deseja cadastrar outro aluno(a)? [S/N] ')).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            break
        else:
            print('Operação Inválida.')
    if r == 'N':
        break
print('=' * 30)
print(f'{'Nº.':<4}{'Nome':<10}{'Média':>8}')
print('=' * 30)
for i, a in enumerate(ficha):
    print(f'{i + 1:<4}{a[0]:<10}{a[2]:>8.1f}')
print('=' * 30)
while True:
    try:
        opc = int(input('Deseja ver as notas de qual aluno(a) (0 para encerrar): '))
        if opc < 0 or opc > len(ficha):
            print('Operação Inválida.')
        elif opc == 0:
            print('Programa Encerrado.')
            break
        else:
            print(f'As notas de {ficha[opc - 1][0]} são: {", ".join(map(str, ficha[opc - 1][1]))}')
    except ValueError:
        print('Operação Inválida.')'''

'''boletim = {}
alunos = []
while True:
    while True:
        boletim['Aluno(a)'] = str(input('Digite o nome do aluno(a): ')).strip().title()
        if boletim['Aluno(a)'] == '':
            print('Operação Inválida.')
        elif any(c.isdigit() for c in boletim['Aluno(a)']):
            print('Operação Inválida.')
        else:
            print('Aluno(a) Cadastrado(a).')
            break
    while True:
        try:
            boletim['Média'] = float(input('Digite a média das notas: '))
            if boletim['Média'] < 0 or boletim['Média'] > 10:
                print('Operação Inválida.')
            else:
                print('Média Cadastrada.')
                if boletim['Média'] > 7:
                    boletim['Status'] = 'Aprovado'
                elif boletim['Média'] >= 5 and boletim['Média'] < 7:
                    boletim['Status'] = 'Recuperação'
                elif boletim['Média'] < 5:
                    boletim['Status'] = 'Reprovado'
                break
        except ValueError:
            print('Operação Inválida.')
    alunos.append(boletim.copy())
    boletim.clear()
    while True:
        r = str(input('Deseja cadastrar um novo(a) aluno(a)? [S/N] ')).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            break
        else:
            print('Operação Inválida.')
    if r == 'N':
        break
for a in alunos:
    for k, v in a.items():
        print(f'{k}: {v}', end=' ')
    print()'''

'''from random import randint
from time import sleep
jogador = {}
jogadores = []
for p in range(1, 5):
    print(f'O jogador {p} jogou o D6.')
    jogador[f'J{p}'] = randint(1, 6)
    sleep(2)
    print(f'O valor foi: {jogador[f'J{p}']}')
    sleep(1)
    jogadores.append(jogador.copy())
    jogador.clear()
jogadores.sort(key=lambda x: list(x.values())[0], reverse=True)
for j in jogadores:
    print(f'{jogadores.index(j) + 1}º lugar: ', end='')
    for k, v in j.items():
        print(f'{k} com o resultado: {v}')'''

'''from random import randint
from time import sleep
from operator import itemgetter
jogador = {}
jogadores = []
for p in range(1, 5):
    print(f'O jogador {p} jogou o D6.')
    resultado = randint(1, 6)
    sleep(2)
    print(f'O valor foi: {resultado}')
    sleep(1)
    jogador['jogador'] = f'J{p}'
    jogador['resultado'] = resultado
    jogadores.append(jogador.copy())
    jogador.clear()
jogadores.sort(key=itemgetter('resultado'), reverse=True)
for i, v in enumerate(jogadores):
    print(f'{i + 1}º lugar: {v['jogador']} com o resultado: {v['resultado']}')'''

'''from datetime import datetime
dados = {}
#pessoas = []
while True:
    while True:
        dados['Nome'] = str(input('Digite seu nome: ')).strip().title()
        if dados['Nome'] == '':
            print('Operação Inválida.')
        elif any(c.isdigit() for c in dados['Nome']):
            print('Operação Inválida.')
        else:
            print('Nome Cadastrado.')
            break
    while True:
        try:
            ano = int(input('Digite seu ano de nascimento: '))
            if ano == 0:
                print('Operação Inválida.')
            else:
                if ano <= 1970:
                    print('Você já é considerado aposentado(a).')
                    break
                else:
                    print('Ano cadastrado.')
                    dados['Idade'] = datetime.now().year - ano
                    break
        except ValueError:
            print('Operação Inválida.')
    while True:
        try:
            dados['CTPS'] = int(input('Carteira de Trabalho (0 se não tiver): '))
            if dados['CTPS'] == 0:
                print('Sem registro de CTPS.')
                break
            else:
                print('CTPS cadastrada.')
                while True:
                    try:
                        dados['Contratação'] = int(input('Ano de Contratação: '))
                        if datetime.now().year - dados['Idade'] < 16:
                            print('Idade ilegal para contratação.')
                        else:
                            print('Ano de Contratação cadastrado.')
                            break
                    except ValueError:
                        print('Operação Inválida.')
                while True:
                    try:
                        dados['Salário'] = float(input('Digite seu salário: '))
                        if dados['Salário'] == 0:
                            print('Salário não registrado.')
                        else:
                            print('Salário registrado.')
                            break
                    except ValueError:
                        print('Operação Inválida.')
                dados['Aposentadoria'] = dados['Idade'] + ((dados['Contratação'] + 35) - datetime.now().year)
                break
        except ValueError:
            print('Operação Inválida.')
    break
for k, v in dados.items():
    print(f'{k}: {v}')'''

'''jogador = {}
while True:
    while True:
        jogador['Nome'] = str(input('Digite o nome do jogador: ')).strip().title()
        if jogador['Nome'] == '':
            print('Nome não cadastrado.')
        elif any(c.isdigit() for c in jogador['Nome']):
            print('Nome não cadastrado.')
        else:
            print('Jogador Cadastrado.')
            break
    while True:
        try:
            partidas = int(input(f'Quantas partidas {jogador['Nome']} jogou? '))
            if partidas == 0:
                print(f'{jogador['Nome']} ainda não foi escalado.')
                break
            elif partidas < 0:
                print('Partidas não cadastradas.')
            else:
                Gols = []
                for x in range(1, partidas + 1):
                    while True:
                        try:
                            gol = int(input(f'Quantos gols na {x}ª partida? '))
                            if gol < 0:
                                print('Operação Inválida.')
                            else:
                                Gols.append(gol)
                                break
                        except ValueError:
                            print('Operação Inválida.')
                jogador['Gols'] = Gols
                break
        except ValueError:
            print('Partidas não cadastradas.')
    Total = sum(Gols)
    jogador['Total'] = Total
    break
print('-=' * 30)
print(jogador)
print('-=' * 30)
for k, v in jogador.items():
    print(f'{k}: {v}')
print('-=' * 30)
print(f'O jogador {jogador["Nome"]} jogou {len(jogador["Gols"])} partidas:')
for i, v in enumerate(jogador['Gols']):
    print(f'Na {i + 1}ª partida: {v} gol(s).')
print(f'Total de gols: {Total}')'''

'''pessoa = {}
pessoas = []
mulheres = []
while True:
    while True:
        pessoa['Nome'] = str(input('Digite o seu nome: ')).strip().title()
        if pessoa['Nome'] == '':
            print('Nome não cadastrado.')
        elif any(c.isdigit() for c in pessoa['Nome']):
            print('Nome não cadastrado.')
        else:
            print('Nome Cadastrado.')
            break
    while True:
        pessoa['Sexo'] = str(input('Digite o seu sexo [M/F/O]: ')).strip().title()
        if pessoa['Sexo'] == '':
            print('Sexo não cadastrado.')
        elif any(c.isdigit() for c in pessoa['Sexo']):
            print('Sexo não cadastrado.')
        else:
            if pessoa['Sexo'] not in 'MFO':
                print('Sexo não cadastrado.')
            else:
                if pessoa['Sexo'][0] == 'M':
                    pessoa['Sexo'] = 'Masculino'
                    print('Sexo Cadastrado.')
                    break
                elif pessoa['Sexo'][0] == 'F':
                    pessoa['Sexo'] = 'Feminino'
                    print('Sexo Cadastrado.')
                    break
                else:
                    pessoa['Sexo'][0] = 'Outro'
                    print('Sexo Cadastrado.')
                    break
    while True:
        try:
            pessoa['Idade'] = int(input('Digite a sua idade: '))
            if pessoa['Idade'] <= 0 or pessoa['Idade'] > 100:
                print('Idade não cadastrada.')
            elif 0 < pessoa['Idade'] <= 100:
                print('Idade Cadastrada.')
                break
        except ValueError:
            print('Idade não cadastrada.')
    if pessoa['Sexo'] == 'Feminino':
        mulheres.append(pessoa.copy())
    pessoas.append(pessoa.copy())
    pessoa.clear()
    while True:
        r = str(input('Deseja realizar um novo cadastro? [S/N] ')).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            break
        else:
            print('Resposta não encontrada.')
    if r == 'N':
        print('Programa Encerrado.')
        break
print(f'Ao todo, temos {len(pessoas)} pessoa(s) cadastrada(s).')
somaidade = 0
for p in pessoas:
    somaidade += p['Idade']
média = somaidade / len(pessoas)
print(f'A média de idade de todas as pessoas é de: {média:.1f}')
print(f'A(s) mulher(es) cadastrada(s) é(são): ')
for m in mulheres:
    print(f'{m['Nome']}', end=', ')
print('\nA(s) pessoa(s) que está(ão) acima da média de idade é(são):')
for p in pessoas:
    if p['Idade'] >= média:
        print(f'{p['Nome']}: {p['Idade']} anos.')'''

'''jogador = {}
jogadores = []
while True:
    while True:
        jogador['Nome'] = str(input('Digite o nome do jogador: ')).strip().title()
        if jogador['Nome'] == '':
            print('Nome não cadastrado.')
        elif any(c.isdigit() for c in jogador['Nome']):
            print('Nome não cadastrado.')
        else:
            print('Jogador Cadastrado.')
            break
    while True:
        try:
            partidas = int(input(f'Quantas partidas {jogador['Nome']} jogou? '))
            if partidas == 0:
                print(f'{jogador['Nome']} ainda não foi escalado.')
                break
            elif partidas < 0:
                print('Partidas não cadastradas.')
            else:
                Gols = []
                for x in range(1, partidas + 1):
                    while True:
                        try:
                            gol = int(input(f'Quantos gols na {x}ª partida? '))
                            if gol < 0:
                                print('Operação Inválida.')
                            else:
                                Gols.append(gol)
                                break
                        except ValueError:
                            print('Operação Inválida.')
                jogador['Gols'] = Gols
                break
        except ValueError:
            print('Partidas não cadastradas.')
    Total = sum(Gols)
    jogador['Total'] = Total
    jogadores.append(jogador.copy())
    jogador.clear()
    while True:
        r = str(input('Deseja cadastrar outro jogador? [S/N] ')).strip().upper()
        if len(r) > 0 and r[0] in 'SN':
            break
        else:
            print('Resposta não encontrada.')
    if r == 'N':
        print('Programa Encerrado.')
        break
print(f'{'Nº':<5}', end='')
for k in jogadores[0].keys():
    print(f'{k:<15}', end='')
print()
print('-' * 50)
for i, v in enumerate(jogadores):
    print(f'{i + 1:<5}', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print()
while True:
    try:
        opc = int(input('Deseja ver estatísticas de qual jogador? (0 para encerrar) '))
        if opc < 0 or opc > len(jogadores):
            print('Jogador Inválido.')
        elif opc == 0:
            print('Programa Encerrado.')
            break
        else:
            print(f'Estastísticas do jogador {jogadores[opc - 1]['Nome']}:')
            for i, g in enumerate(jogadores[opc - 1]['Gols']):
                print(f'Na {i + 1}ª partida: {g} gols.')
    except ValueError:
        print('Operação Inválida.')'''

#função
'''def área(a, b):
    x = a * b
    print(f'A base do terreno mede {a:.2f}m.')
    print(f'A altura do terreno mede {b:.2f}m.')
    print(f'Portanto, a área total vale {x:.2f}m².')

while True:
    try:
        base = float(input('Quantos metros tem a base do terreno?\n'))
        if base <= 0:
            print('Medição Inválida.')
        else:
            print('Medição feita com sucesso.')
            break
    except ValueError:
        print('Medição Inválida.')
while True:
    try:
        altura = float(input('Quantos metros tem a altura do terreno?\n'))
        if altura <= 0:
            print('Medição Inválida.')
        else:
            print('Medição feita com sucesso.')
            break
    except ValueError:
        print('Medição Inválida.')
área(base, altura)'''

'''def escreva(msg):
    tam = len(msg) + 4
    print('~' * tam)
    print(f'  {msg}')
    print('~' * tam)
escreva('Gustavo Ferreira Sodré')
escreva('Dragon Ball')
escreva('Rock and Roll')'''

'''from time import sleep
def contagem(x, y, z):
    if x > y and z > 0:
        print('-=' * 20)
        print(f'Contagem de {x} até {y} de {z} em {z}.')
        sleep(2)
        for i in range(x, y - 1, -z):
            print(f'{i} ', end='', flush=True)
            sleep(1)
        print('FIM!')
    if x > y and z < 0:
        print('-=' * 20)
        print(f'Contagem de {x} até {y} de {z * -1} em {z * -1}.')
        sleep(2)
        for i in range(x, y - 1, z):
            print(f'{i} ', end='', flush=True)
            sleep(1)
        print('FIM!')
    if x < y:
        print('-=' * 20)
        print(f'Contagem de {x} até {y} de {z} em {z}.')
        sleep(2)
        for i in range(x, y + 1, z):
            print(f'{i} ', end='', flush=True)
            sleep(1)
        print('FIM!')

contagem(1, 10, 1)
contagem(10, 0, 2)
print('-=' * 20)
print('Agora é sua vez de personalizar!!!')
while True:
    try:
        início = int(input('Digite o início da contagem: '))
        break
    except ValueError:
        print('Operação Inválida.')
while True:
    try:
        fim = int(input('Digite o fim da contagem: '))
        break
    except ValueError:
        print('Operação Inválida.')
while True:
    try:
        passo = int(input('Digite o passo da contagem: '))
        break
    except ValueError:
        print('Operação Inválida.')
contagem(início, fim, passo)'''

'''from random import randint
def maior(lst):
    if not lst:
        print('-=' * 30)
        print('Analisando os seguintes valores:')
        print('Nenhum valor foi analisado.')
        print(f'Foram ao todo {len(lst)} valor(es).')
        print(f'O maior valor foi 0.')
    else:
        print('-=' * 30)
        print('Analisando os seguintes valores:')
        print(', '.join(map(str, lst)))
        print(f'Foram ao todo {len(lst)} valor(es).')
        for i, v in enumerate(lst):
            maiornum = max(lst)
        print(f'O maior valor foi {maiornum}.')


valores1 = []
for x in range(6):
    x = randint(0, 10)
    if x not in valores1:
        valores1.append(x)
valores2 = []
for x in range(4):
    x = randint(0, 10)
    if x not in valores2:
        valores2.append(x)
valores3 = []
valores4 = []
for x in range(2):
    x = randint(0, 10)
    if x not in valores4:
        valores4.append(x)
maior(valores1)
maior(valores2)
maior(valores3)
maior(valores4)'''

'''def maior(* num):
    cont = maior = 0
    print('-=' * 30)
    print('Analisando os valores passados...')
    for valor in num:
        print(f'{valor} ', end='', flush=True)
        if cont == 0:
            maior = valor
        else:
            if valor > maior:
                maior = valor
        cont += 1
    print(f'Foram informados {cont} valor(es) ao todo.')
    print(f'O maior valor informado foi {maior}.')

maior(2, 9, 4, 5, 7, 1)
maior(4, 7, 0)
maior(1, 2)
maior(6)
maior()'''

'''from random import randint
from time import sleep
def sortear(lst):
    print('Sorteando 6 valores inteiros para a lista.')
    for x in range(6):
        while True:
            x = randint(0, 10)
            if len(lst) < 6:
                if x not in lst:
                    lst.append(x)
            else:
                break
    for i, v in enumerate(lst):
        print(lst[i], end=' ', flush=True)
        sleep(1)
    print('\nPronto!!!')
def somapar(lst):
    soma = 0
    for x in lst:
        if x % 2 == 0:
            soma += x
    print(f'A soma dos valores pares é igual a {soma}.')

valores = []
sortear(valores)
somapar(valores)'''

"""def voto(ano):
    from datetime import date
    atual = date.today().year
    idade = atual - ano
    if idade < 16:
        return f'Com {idade} anos: Não Vota!'
    elif 16 <= idade < 18 or idade > 65:
        return f'Com {idade} anos: Voto Opcional!'
    else:
        return f'Com {idade} anos: Voto Obrigatório!'
    
while True:
    try:
        nascimento = int(input('Qual o seu ano de nascimento?\n'))
        if nascimento < 1900:
            print('Ano fora do escopo do programa.')
        else:
            print('Ano Cadastrado.')
            break
    except ValueError:
        print('Operação Inválida.')

print(voto(nascimento))"""

"""def fatorial(num = 1, show=False):
    f = 1
    if num == 0 or num == 1:
        print('Fatorial de 0 é igual a:')
        return f
    else:
        print(f'O fatorial de {num} é igual a:')
        for c in range(num, 0, -1):
            f *= c
            if num > 1:
                if show:
                    print(c, end='')
                    if c > 1:
                        print(' x ', end='')
                    else:
                        print(' = ', end='')
                        return f
        return f
    

while True:
    try:    
        n = int(input('Digite um número para saber seu fatorial: '))
        if n < 0:
            print('Números negativos não são permitidos.')
        else:
            print('Número Cadastrado.')
            break
    except ValueError:
        print('Operação Inválida.')
while True:
    try:
        show = int(input('Você quer que mostre a conta do fatorial?\n[1] Sim\n[2] Não\nDigite a opção: '))
        if show <= 0 or show > 2:
            print('Opção Inválida.')
        else:
            if show == 1:
                show = True
                break
            else:
                show = False
                break
    except ValueError:
        print('Opção Inválida.')
            
print(fatorial(n, show))"""

"""def ficha(jog = '<desconhecido>', gol = 0):
    print(f'O jogador {jog} fez {gol} gol(s) no campeonato.')


while True:
    nome = str(input('Digite o nome do jogador: ')).strip().title()
    gols = str(input('Digite quantos gols ele fez: ')).strip()
    if nome == '':
        if gols.isnumeric():
            gols = int(gols)
            ficha(gol = gols)
            break
        elif gols == '':
            gols = 0
            ficha(gol = gols)
            break
        else:
            gols = 0
            ficha(gol = gols)
            break
    else:
        ficha(nome, gols)
        break"""
    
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
    return valor

n = LeiaInt('Digite um número: ')
print(f'Você acabou de digitar o número {n}.')"""

"""def boletim(* num, sit=False):
    boletim = {}
    boletim['Total'] = len(num)
    boletim['Maior'] = float(max(num))
    boletim['Menor'] = float(min(num))
    boletim['Média'] = float(f'{sum(num) / len(num):.2f}')
    if sit:
        if boletim['Média'] >= 7.0:
            boletim['Situação'] = 'Boa'
        elif 5.5 <= boletim['Média'] < 7.0:
            boletim['Situação'] = 'Razoável'
        else:
            boletim['Situação'] = 'Ruim'
    return boletim
        
    
notas = boletim(2, 6, 8, 5, sit=True)    
print(notas)"""

"""from time import sleep
c = ('\033[m',        #0 - sem cor
     '\033[0;30;41m', #1 - vermelhor
     '\033[0;30;42m', #2 - verde
     '\033[0;30;43m', #3 - amarelo
     '\033[0;30;44m', #4 - azul
     '\033[0;30;45m', #5 - roxo
     '\033[7;30m'     #6 - branco
     );

def ajuda(com):
    título(f'Acessando o manual do comando \'{com}\'', 4)
    print(c[6], end='')
    help(com)
    print(c[0], end='')
    sleep(2)

def título(msg, cor=0):
    tam = len(msg) + 4
    print(c[cor], end='')
    print('-' * tam)
    print(f'  {msg}  ')
    print('-' * tam)
    print(c[0], end='')
    sleep(1)

comando = ''
while True:
    título('Sistema de Ajuda PyHELP', 2)
    comando = str(input('Função ou Biblioteca (Fim para encerrar) > ')).strip()
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)
título('Até Logo!', 1)"""

#módulos e pacotes

'''import teste

p = teste.validacao_de_numero(int, 'Digite um valor: R$', 'Valor Inválido. Tente Novamente.', 'Valor Salvo com Sucesso!.', 1)
print(teste.moedas_metade(p, True))
print(teste.modeas_dobro(p, True))
print(teste.moedas_aumento(p, 10, True))
print(teste.moedas_reducao(p, 13, True))'''

'''import teste

p = teste.validacao_de_numero(int, 'Digite um valor: R$', 'Valor Inválido. Tente Novamente.', 'Valor salvo com sucesso!', 1)
print(teste.moedas_resumo(p, 80, 35))'''

'''import teste

num1 = teste.validacao_de_numero(int, 'Digite um número inteiro: ', 'Erro! Número Inválido.', 'Número Cadastrado.', 0)
num2 = teste.validacao_de_numero(float, 'Digite um número real: ', 'Erro! Número Inválido.', 'Número Cdastrado', 0)
print(f'O número inteiro foi {num1} e o número real foi {num2}.')'''

'''import urllib
import urllib.request

try:
    site = urllib.request.urlopen('https://www.youtube.com/')
except urllib.error.URLError:
    print('O site não está acessível no momento.')
else:
    print('O site está acessível no momento.')'''


