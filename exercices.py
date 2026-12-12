"""
01 - área de um retângulo
02 - área de um quadrado
03 - se o produto que você quer avaliar custa (??) reais, qual será o valor do mesmo com desconto de (??)%
04 - área de um círculo - pi = 3,141592
05 - conversão de reais para dólar
06 - conversão de dólar para reais
"""
#01 área de um retângulo
"""print('calcule a área do retângulo.')

base = input('qual a base do retângulo? ')
altura = input('qual a altura do retângulo? ')
área = float(base) * float(altura)

print(f'a área do retângulo é igual a sua base x altura, logo: {área}')"""

#02 área de um quadrado
"""print('calcule a área do quadrado.')

base = input('qual a base do quadrado? ')
altura = input('qual a altura do quadrado? ')
área = float(base) * float(altura)

print(f'a área do quadrado é igual a sua base x altura, logo: {área}')"""

"""#03 se o produto que você quer avaliar custa (??) reais, qual será o valor do mesmo com desconto de (??)%
print('encontre o valor final do produto, com desconto.')

valor_inicial = input('qual o valor deste produto? ')

print('este produto tem um desconto aplicado.')
desconto = input('qual o desconto? ')
valor_desconto = float(valor_inicial) * float(desconto) / 100
print(f'o valor do desconto é de: {valor_desconto}')

valor_final = float(valor_inicial) -  float(valor_desconto)
print(f'logo, o valor final desse produto é de: {valor_final}')"""

"""#04 área de um círculo - pi = 3,141592
print('calcule a área do círculo.')

pi = input('qual o valor de pi? ')
raio = input('qual o valor do raio do círculo? ')
área = float(pi) * float(raio)**2

print(f'assim, o valor da área do círculo é pi x r2, logo: {área}')"""

"""#05 conversão de reais para dólares
print('calcule a conversão de reais para dólares.')

real = input('qual o valor em reais para conversão? ')
cotação = input('qual o valor da cotação atual? ')
valor_dólar = float(real) / float(cotação)

print(f'o valor da conversão para dólares seria de: {valor_dólar}')"""

"""#06 conversão de dólares para reais
print('calcule a conversão de reais para dólares.')

dólar = input('qual o valor em dólares para conversão? ')
cotação = input('qual o valor da cotação atual? ')
valor_real = float(dólar) * float(cotação)

print(f'o valor da conversão para reais seria de: {valor_real}')"""

#exercicios

"""idade = input('qual a sua idade? ')
if int(idade) < 16:
    print("menor")
elif int(idade) > 18:
    print("maior")
else:
    print("emancipado")"""

"""idade = input("olá nadador. quantos anos você tem? ")
if int(idade) > 4 and int(idade) < 8:
    print("infantil a")
elif int(idade) > 7 and int(idade) < 11:
    print("infantil b")
elif int(idade) > 10 and int(idade) < 14:
    print("juvenil a")
elif int(idade) > 13 and int(idade) < 17:
    print("juvenil b")
else:
    print("adulto")"""

"""salário = input("quanto é seu salário? ")
if float(salário) <= 2.000:
    print("isento de IR")
elif float(salário) > 2.000 and float(salário) <= 3.000:
    print("vamos calcular seu IR de 7.5%")
    diferença = float(salário) - 2.000
    print(f"o valor para o IR será de: {diferença}")
    print("para calcular seu IR, faremos esse valor, multiplicado por 7.5%.")
    IR = float(diferença) * 7.5 / 100
    print(f"logo, seu IR será de: {IR}")
    print("a partir disso, faremos o cálculo do do seu salário final")
    salário_final = float(salário) - float(IR)
    print(f"logo, seu salário final é de: {salário_final}")
elif float(salário) > 3.000 and float(salário) <= 4.000:
    print("vamos calcular seu IR de 15%")
    diferença = float(salário) - 3.000
    print(f"o valor para o IR será de: {diferença}")
    print("para calcular seu IR, faremos esse valor, multiplicado por 15%.")
    IR = float(diferença) * 15 / 100
    print(f"logo, seu IR será de: {IR}")
    print("a partir disso, faremos o cálculo do do seu salário final")
    salário_final = float(salário) - float(IR)
    print(f"logo, seu salário final é de: {salário_final}")
elif float(salário) > 4.000 and float(salário) <= 5.000:
    print("vamos calcular seu IR de 22.5%")
    diferença = float(salário) - 4.000
    print(f"o valor para o IR será de: {diferença}")
    print("para calcular seu IR, faremos esse valor, multiplicado por 22.5%.")
    IR = float(diferença) * 22.5 / 100
    print(f"logo, seu IR será de: {IR}")
    print("a partir disso, faremos o cálculo do do seu salário final")
    salário_final = float(salário) - float(IR)
    print(f"logo, seu salário final é de: {salário_final}")
elif float(salário) > 5.000:
    print("vamos calcular seu IR de 27.5%")
    diferença = float(salário) - 5.000
    print(f"o valor para o IR será de: {diferença}")
    print("para calcular seu IR, faremos esse valor, multiplicado por 27.5%.")
    IR = float(diferença) * 27.5 / 100
    print(f"logo, seu IR será de: {IR}")
    print("a partir disso, faremos o cálculo do do seu salário final")
    salário_final = float(salário) - float(IR)
    print(f"logo, seu salário final é de: {salário_final}")"""

"""nome = 'gustavo'
idade = 27

print(f"Olá {nome}, bem vindo. Você tem {idade} anos.")"""

"""print('média de aprovação.')
nota = input('qual a sua média final? ')

if float(nota) >= 7.:
    print('aprovado')
elif float(nota) < 7. and float(nota) >= 5.:
    print('recuperação')
else:
    print('reprovado')"""

"""a = 0
while a <= 10:
    print(a <= 10)
    print(a)
    if a == 10:
        break
    a = a + 1
else:
    print(f'o valor de a não é menor ou igual a 10. valor de a: {a}')"""
"""
from time import sleep
for cont in range(10, -1, -1):
    print(cont)
    sleep(1)
print("BUM!! BUM!! POOOW!!")"""