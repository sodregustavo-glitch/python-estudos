'''import moduletest

while True:
    try:
        n = int(input('Digite um número: '))
        if n <= 0:
            print('Número inválido. Digite um número inteiro positivo.')
        else:
            print('Número Cadastrado com Sucesso!')
            break
    except ValueError:
        print('Operação Inválida.')

print(f'O fatorial de {n} é igual a: {moduletest.fatorial(n)}')'''

'''from sub_pasta import test2

while True:
    try:
        n = int(input('Digite um número: '))
        if n <= 0:
            print('Número inválido. Digite um número inteiro positivo.')
        else:
            print('Número Cadastrado com Sucesso!')
            break
    except ValueError:
        print('Operação Inválida.')

print(f'A raiz quadrada de {n} é igual a: {test2.raiz_quadrada(n)}')'''

#1. A série de Fibonacci é formada pela sequência 1,1,2,3,5,8,13,21,34,55,... 
# Faça um programa capaz de gerar a série até o n−ésimo termo.

'''import moduletest

while True:
    num = moduletest.validacao_numero_positivo_input(int, 'Digite o número de termos para a sequência: ')
    print(moduletest.fibonacci(num))
    r = moduletest.validacao_de_continuidade('Deseja pedir uma nova quantidade de termos? [S/N] ')
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado.')
        break'''

#2. Faça um programa que calcule o fatorial de um número inteiro fornecido pelo usuário.

'''import moduletest

while True:
    num = moduletest.validacao_numero_positivo_input(int, 'Digite um número positivo para calcular seu fatorial: ')
    print(moduletest.fatorial(num))
    r = moduletest.validacao_de_continuidade('Deseja saber outro fatorial de um número? [S/N] ')
    if r in ['NÃO', 'NAO', 'N']:
        print('Programa Encerrado.')
        break'''

#3. Faça um programa que, dado um conjunto de N números, 
# determine o menor valor, o maior valor e a soma dos valores.

'''import moduletest

valores = []

while True:
    num = moduletest.validacao_numero_positivo_input(int, 'Digite um número inteiro positivo: ')
    valores.append(num)
    r = moduletest.validacao_de_continuidade('Deseja adicionar mais algum número? [S/N] ')
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado.')
        break

print(moduletest.menor_maior_e_soma_valor(valores))'''

#4. Faça um programa que calcule o mostre a média aritmética de N notas.

'''import moduletest

notas = []
while True:
    nota = moduletest.validacao_numero_positivo_input(float, 'Digite uma nota acima de 0: ')
    notas.append(nota)
    r = moduletest.validacao_de_continuidade('Deseja adicionar outra nota? [S/N] ')
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado.')
        break

print(f'A média das notas apresentadas é: {sum(notas) / len(notas):.1f}.')'''

#5. Faça um programa que peça para n pessoas a sua idade, ao final o programa devera 
# verificar se a média de idade da turma varia entre 1 e 25,26 e 60 e maior que 60; 
# e então, dizer se a turma é jovem, adulta ou idosa, conforme a média calculada.

'''import moduletest

idades = []

while True:
    idade = moduletest.validacao_idade_input(int, 'Digite a idade do aluno: ')
    idades.append(idade)
    r = moduletest.validacao_de_continuidade('Deseja adicionar a idade de outro aluno? [S/N] ')
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado.')
        break

media = moduletest.media(idades)
print(f'A média de idade da turma é de: {media:.1f} anos.')
if media > 1 and media < 25:
    print('O que caracteriza a turma como Jovem.')
elif media > 26 and media < 60:
    print('O que caracteriza a turma como Adulta.')
else:
    print('O que caracateriza a turma como Idosa.')'''

#6. Numa eleição existem três candidatos. Faça um programa que peça o número total de eleitores. 
# Peça para cada eleitor votar e ao final mostrar o número de votos de cada candidato.

'''from sub_pasta import test2

eleitores = test2.input_de_eleitores()
votos = test2.leitura_de_votos(eleitores)
v, q = test2.analise_dos_votos(votos)
print(f'O vencedor foi o {v} com {q} votos.')'''

