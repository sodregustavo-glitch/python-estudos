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

"""emprestimo = input('qual o valor do emprestimo? ')
juros = input('qual o valor dos juros? ')
valor_juros = float(emprestimo) * float(juros)/100
print(f'o valor dos juros é de: {valor_juros}')
valor_total = float(emprestimo) + float(valor_juros)
print(f'com isso, o valor com juros é de: {valor_total}')

print('mas, eu quero parcelar.')
parcelas = input('quantas vezes? ')
valor_parcelas = float(valor_total)/float(parcelas)
print(f'o valor das parcelas será de: {valor_parcelas}')"""

"""nome = "gustavo"
idade = 27
cidade = "fortaleza"

print(f'olá, meu nome é {nome}, eu tenho {idade} anos e moro na cidade de {cidade}')"""

"""numeros = [10, 20, 30, 40, 50]

soma  = 0
for numero in numeros:
    soma += numero
media = soma / len(numeros)
print(media)"""

"""gastos_joao = [300, 500, 200, 800]
gastos_pedro = [200, 400, 500, 700]

gasto_total_joao = sum(gastos_joao)
print(gasto_total_joao)
gasto_total_pedro = sum(gastos_pedro)
print(gasto_total_pedro)

if gasto_total_joao < gasto_total_pedro: print('pedro gastou mais que joao')
elif gasto_total_joao == gasto_total_pedro: print('ambos gastaram a mesma quantia')
elif gasto_total_joao > gasto_total_pedro: print('joao gastou mais que pedro')"""

"""palavras = ["python", "asimov", "código", "web", "programação"]

maior_palavra = palavras[0]
menor_palavra = palavras[0]

for palavra in palavras:
    if len(palavra) > len(maior_palavra):
        maior_palavra = palavra
    if len(palavra) < len(menor_palavra):
        menor_palavra = palavra

print("A maior palavra é:", maior_palavra)
print("A menor palavra é:", menor_palavra)"""

'''numeros = [32, 10, 58, 30, 55, 12, 28, 51]

numeros.sort()
segundo_maior = numeros[-2]

print("O segundo maior valor da lista é:", segundo_maior)'''


"""numero = int(input('jogo de adivinhacao! escolha um numero: '))
print(45 * '-')
print(45 * '-')
print(45 * '-')
print(45 * '-')
print(45 * '-')
print(45 * '-')
print(45 * '-')

while True:
    print('adivinhe o numero:')
    palpite = int(input())
    if palpite < int(numero - 15): print('esta frio: mais')
    elif palpite > int(numero - 15) and palpite < int(numero - 5): print('esta morno: mais')
    elif palpite >= int(numero - 5) and palpite <= int(numero - 1): print('esta quente')
    elif palpite >= int(numero + 1) and palpite <= int(numero + 5): print('esta quente')
    elif palpite > int(numero + 5) and palpite < int(numero + 15): print('esta morno: menos')
    elif palpite > int(numero + 15): print('esta frio: menos')
    elif palpite == numero: 
        print('voce acertou')
        break"""

#def soma(n):
#    t0 = 1
#    soma = 0
#    for i in range(1, n + 1):
#        soma += t0
#        t0 += 2
#    return soma

#qtd = int(input('Quantos termos quer somar? '))
#print(f'Soma dos {qtd} primeiros termos: {soma(qtd)}')

#def soma_n_termos_pa_simples(n):
#    return n ** 2

#qtd = int(input('Quantos termos quer somar? '))
#print(f'Soma dos {qtd} primeiros termos: {soma_n_termos_pa_simples(qtd)}')

'''votos = {'Candidato 1': 0, 'Candidato 2': 0, 'Candidato 3': 0, 'Voto Nulo': 0} 
for x in range(1, 6):
    while True:
        try:
            num = int(input('Digite um número: '))
            if num <= 0 or num > 4:
                print('Inválido.')
            else:
                if num == 1:
                    votos['Candidato 1'] += 1
                    break
                elif num == 2:
                    votos['Candidato 2'] += 1
                    break
                elif num == 3:
                    votos['Candidato 3'] += 1
                    break
                else:
                    votos['Voto Nulo'] += 1
                    break
        except ValueError:
            print('Inválido.')
print(votos)'''

'''nome = []
altura = []
peso = []
dados = [{'Gustavo': {'Altura': 1.73, 'Peso': 87}}, {'Ferreira': {'Altura': 1.80, 'Peso': 90}}]
for i, j in enumerate(dados):
    for k, v in j.items():
        print(f'Aluno {k}: {v['Altura']}m e {v['Peso']}kg.')
        nome.append(k)
        altura.append(v['Altura'])
        peso.append(v['Peso'])

aluno_alto = [max(altura), nome[altura.index(max(altura))]]
aluno_baixo = [min(altura), nome[altura.index(min(altura))]]
aluno_gordo = [max(peso), nome[peso.index(max(peso))]]
aluno_magro = [min(peso), nome[peso.index(min(peso))]]
media_altura = float(f'{(sum(altura) / len(altura)):.1f}')
media_peso = float(f'{(sum(peso) / len(peso)):.1f}')
print(aluno_alto)
print(aluno_baixo)
print(aluno_gordo)
print(aluno_magro)
print(media_altura)
print(media_peso)'''

'''def resultado_final(dic):
    for k, v in dic.items():
        print(f'Atleta: {k}.')
        for i, j in enumerate(v):
            print(f'{i + 1}º Salto: {j}m.')
    print()
    for v in dic.values():
        print(f'Melhor Salto: {max(v)}m.')
        print(f'Pior Salto: {min(v)}m.')
        print(f'Média dos demais saltos: {(sum(v) - (max(v) + min(v))) / (len(v) - 2):.2f}m.')
    print()
    print('Resultado Final:')
    for k, v in dic.items():
        print(f'{k}: {(sum(v) - (max(v) + min(v))) / (len(v) - 2):.2f}m.')


resultado = {}
atleta = 'Gustavo'
saltos = [6.5, 6.3, 6.4, 6.5, 6.3]
resultado[atleta] = saltos
resultado_final(resultado)'''

