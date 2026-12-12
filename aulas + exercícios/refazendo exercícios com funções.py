#1. A série de Fibonacci é formada pela sequência 1,1,2,3,5,8,13,21,34,55,... 
# Faça um programa capaz de gerar a série até o n−ésimo termo.

'''def termo_fibinacci():
    while True:
        try:
            num = int(input('Quantos termos você quer da sequência de fibonacci?\n'))
            if num <= 0:
                print('Opção Inválida.')
            else:
                termos = [1, 1]
                ultimo = 1
                penultimo = 1
                if num == 1:
                    return termos[0]
                elif num == 2:
                    return f'{' - '.join(map(str, termos))}'
                else:
                    count = 3
                    while count <= num:
                        termo = ultimo + penultimo
                        penultimo = ultimo
                        ultimo = termo
                        count += 1
                        termos.append(termo)
                    return f'{' - '.join(map(str, termos))}'
        except ValueError:
            print('Opção Inválida.')
    

def validacao_de_continuiade():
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
        
while True:
    termo = termo_fibinacci()
    print(termo)
    r = validacao_de_continuiade()
    if r in ['NÃO', 'NAO', 'N']:
        break'''

#2. Faça um programa que calcule o fatorial de um número inteiro fornecido pelo usuário.

'''def fatorial():
    f = 1
    while True:
        try:
            num = int(input('Digite um número para saber seu fatorial:\n'))
            if num < 0:
                print('Operação Inválida.')
            elif num == 0:
                print('O fatorial de 0 é igual a: ', end='')
                return f
            elif num == 1:
                print('O fatorial de 1 é igual a: ', end='')
                return f
            else:
                for x in range(num, 0, -1):
                    f *= x
                    if num > 1:
                        print(x, end='')
                        if x > 1:
                            print(' x ', end='')
                        else:
                            print(' = ', end='')
                            return f
        except ValueError:
            print('Operação Inválida.')

def validacao_de_continuiade():
    while True:
        r = str(input('Deseja ver outro número? [S/N]\n')).strip().upper()
        if r == '':
            print('Opção Inválida.')
        elif any(c.isdigit() for c in r):
            print('Opção Inválida.')
        elif r not in ['S','SIM', 'N', 'NÃO', 'NAO']:
            print('Opção Inválida.')
        else:
            return r
        

while True:
    num = fatorial()
    print(num)
    r = validacao_de_continuiade()
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado.')
        break'''

#3. Faça um programa que, dado um conjunto de N números, 
# determine o menor valor, o maior valor e a soma dos valores.

'''def leitura_de_numero():
    while True:
        try:
            quant = int(input('Quantos números você quer adicionar ao programa?\n'))
            if quant <= 0:
                print('Quantidade inválida para o programa.')
            else:
                print('Quantidade Cadastrada.')
                return quant
        except ValueError:
            print('Quantidade inválida para o programa.')


def processamento_de_numero(n):
    numeros = []
    for x in range(1, n + 1):
        while True:
            try:
                num = int(input(f'Digite o {x}º número: '))
                numeros.append(num)
                break
            except ValueError:
                print('Operação Inválida.')
    return numeros


lista = processamento_de_numero(leitura_de_numero())
print(f'A soma dos números adicionados é igual a: {sum(lista)}')
print(f'O maior número cadastrado foi: {max(lista)}')
print(f'O menor número cadastrado foi: {min(lista)}')'''

#4. Faça um programa que calcule o mostre a média aritmética de N notas.

'''def leitura_de_notas():
    while True:
        try:
            quant = int(input('Digite quantas notas deseja adicionar: '))
            if quant <= 0:
                print('Quantidade inválida para o programa.')
            else:
                return quant
        except ValueError:
            print('Quantidade inválida para o programa.')


def processamento_de_notas(n):
    notas = []
    for x in range(1, n + 1):
        while True:
            try:
                nota = float(input(f'Digite a {x}ª nota: '))
                if nota < 0:
                    print('Nota Inválida por ser menor que 0.')
                else:
                    print('Nota Cadastrada.')
                    notas.append(nota)
                    break
            except ValueError:
                print('Nota Inválida.')
    return notas


def media_de_notas(lst):
    media = sum(lst) / len(lst)
    return media


notas = processamento_de_notas(leitura_de_notas())
média = media_de_notas(notas)
print(f'As notas adicionadas foram: {', '.join(map(str, notas))}.')
print(f'A média das notas adicionadas é de: {média:.1f}')'''

#5. Faça um programa que peça para n pessoas a sua idade, ao final o programa devera 
# verificar se a média de idade da turma varia entre 1 e 25,26 e 60 e maior que 60; 
# e então, dizer se a turma é jovem, adulta ou idosa, conforme a média calculada.

'''def quantidade_de_pessoas():
    while True:
        try:
            quant = int(input('Digite a quantidade de alunos na turma: '))
            if quant <= 0:
                print('Quantidade Inválida.')
            else:
                return quant
        except ValueError:
            print('Quantidade Inválida.')


def processamento_de_idades(n):
    idades = []
    for x in range(1, n + 1):
        while True:
            try:
                idade = int(input(f'Qual a idade do {x}º aluno?\n'))
                if idade <= 0:
                    print('Idade inválida para o programa.')
                else:
                    print('Idade Cadastrada.')
                    idades.append(idade)
                    break
            except ValueError:
                print('Idade Inválida.')
    return idades


def media_idade(lst):
    media = sum(lst) / len(lst)
    if 1 < media < 25:
        print('A turma é considerada jovem, pois a média de idade é de: ', end='')
        return media
    elif 26 < media < 60:
        print('A turma é considerada adulta, pois a média de idade é de: ', end='')
        return media
    else:
        print('A turma é considerada idosa, pois a média de idade é de: ', end='')
        return media
    
    
turma_idades = processamento_de_idades(quantidade_de_pessoas())
média = media_idade(turma_idades)
print(f'{média:.1f} anos.')'''

#6. Numa eleição existem três candidatos. Faça um programa que peça o número total de eleitores. 
# Peça para cada eleitor votar e ao final mostrar o número de votos de cada candidato.

"""def input_de_eleitores():
    while True:
        try:
            quant = int(input('Quantos eleitores estão presentes na sessão?\n'))
            if quant <= 0:
                print('Quantidade inválida para o programa.')
            else:
                print('Eleitores Cadastrados.')
                return quant
        except ValueError:
            print('Quantidade Inválida para o programa.')


def leitura_de_votos(n):
    votos = {'Candidato 1': 0, 'Candidato 2': 0, 'Candidato 3': 0, 'Voto Nulo': 0}
    for x in range(1, n + 1):
        while True:
            try:
                voto = int(input('''Qual candidato merece seu voto?\n[1] Candidato 1\n[2] Candidato 2\n[3] Candidato 3\n[4] Voto Nulo
Digite seu voto: '''))
                if voto < 1 or voto > 4:
                    print('Voto inválido para o programa.')
                    print()
                else:
                    if voto == 1:
                        print('Voto cadastrado com sucesso!')
                        print()
                        votos['Candidato 1'] += 1
                        break
                    elif voto == 2:
                        print('Voto cadastrado com sucesso!')
                        print()
                        votos['Candidato 2'] += 1
                        break
                    elif voto == 3:
                        print('Voto cadastrado com sucesso!')
                        print()
                        votos['Candidato 3'] += 1
                        break
                    else:
                        print('Voto cadastrado com sucesso!')
                        print()
                        votos['Voto Nulo'] += 1
                        break
            except ValueError:
                print('Voto inválido para o programa.')
                print()
    return votos


def analise_dos_votos(dct):
    for k, v in dct.items():
        print(f'{k}: {v} voto(s).')
    chave_vencedor = max(dct, key=dct.get)
    vencedor = (chave_vencedor, dct[chave_vencedor])
    return vencedor
        

votos = leitura_de_votos(input_de_eleitores())
print()
vencedor = analise_dos_votos(votos)
print()
print(f'O vencedor das eleições é: {vencedor[0]} com {vencedor[1]} voto(s).')"""

#7. Faça um programa que calcule o número médio de alunos por turma. 
# Para isto, peça a quantidade de turmas e a quantidade de alunos para cada turma. 
# As turmas não podem ter mais de 40 alunos.

'''def numero_de_turmas():
    while True:
        try:
            turmas = int(input('Digite o número de turmas a serem analisadas: '))
            if turmas <= 0:
                print('Número Inválido.')
            else:
                print('Número de turmas cadastrado.')
                return turmas
        except ValueError:
            print('Número Inválido.')


def alunos_por_turma(n):
    QuantAlunos = []
    for x in range(1, n + 1):
        while True:
            try:
                quant = int(input(f'Digite a quantidade de alunos na {x}ª turma: '))
                if quant < 10 or quant > 40:
                    print('Quantidade de alunos menor que 10 ou maior que 40 são inválidos.')
                else:
                    print('Quantidade de alunos cadastrado.')
                    QuantAlunos.append(quant)
                    break
            except ValueError:
                print('Quantidade de alunos inválida.')
    return QuantAlunos


def media_de_alunos(lst):
    media = sum(lst) / len(lst)
    return media


numero_de_alunos = alunos_por_turma(numero_de_turmas())
media = media_de_alunos(numero_de_alunos)
print(f'A média de alunos por turma é de: {media:.1f} alunos.')'''

#8. O Sr. Manoel Joaquim possui uma grande loja de artigos de R$ 1,99, com cerca de 10 caixas. 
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

'''def tabela_de_preços():
    valor = 1.99
    for x in range(1, 51):
        valor_total = x * valor
        print(f'{x} produto(s) - R${valor_total:.2f}')


def quantidade_de_produtos():
    while True:
        try:
            quant = int(input('Quantos produtos o cliente pretende levar?\n'))
            if quant <= 0:
                print('Quantidade Inválida.')
            elif quant > 50:
                print('Quantidade acima do permitido pela loja.')
            else:
                print('Quantidade Cadastrada.')
                return quant
        except ValueError:
            print('Quantidade Inválida.')


def total_a_pagar(n):
    valor = 1.99
    valor_total = n * valor
    return valor_total


def nota_fiscal(n):
    print('=' * 50)
    print(f'{f'O valor total da sua compra é de: R${n:.2f}':^50}')
    print('=' * 50)    

tabela_de_preços()
print()
total = total_a_pagar(quantidade_de_produtos())
nota_fiscal(total)'''

#9. O Sr. Manoel Joaquim expandiu seus negócios para além dos negócios de 1,99 e agora possui uma loja de 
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

'''def caixa_supermercado():
    caixa = []
    while True:
        try:
            valor = float(input('Informe o valor do produto apresentado (digite 0 para encerrar): R$'))
            if valor == 0:
                print('Programa Encerrado.')
                break
            elif valor < 0:
                print('Valor Inválido.')
            else:
                print('Produto Cadastrado.')
                caixa.append(valor)
        except ValueError:
            print('Operação Inválida.')
    return caixa


def pagamento(lst):
    print('=' * 50)
    for i, v in enumerate(lst):
        print(f'Produto {i + 1}: R${v:.2f}')
    print('=' * 50)
    print(f'Total a pagar: R${sum(lst):.2f}')
    print('=' * 50)
    return sum(lst)


def forma_de_pagamento(n):
    def nota_fiscal1(m):
        print('=' * 50)
        print(f'Troco: R${m:.2f}')
        print('=' * 50)

    
    def nota_fiscal2(l):
        print('=' * 50)
        print(f'Compra parcelada em 2x de: R${l:.2f}')
        print('=' * 50)


    def nota_fiscal3(k):
        print('=' * 50)
        print(f'Compra parcelada em 3x de: R${k:.2f}')
        print('=' * 50)    
    
    if n >= 15.0:
        while True:
            try:
                forma = int(input('Qual a forma de pagamento?\n[1] Dinheiro\n[2] Débito\n[3] Crédito\nDigite a opção: '))
                if forma < 1 or forma > 3:
                    print('Forma de pagamneto inválida.')
                else:
                    if forma == 1:
                        while True:
                            try:
                                quantia = float(input('Qual foi o valor recebido em dinheiro? R$'))
                                if quantia <= 0:
                                    print('Valor Inválido.')
                                elif quantia < n:
                                    print('Valor recebido é menor que o valor a pagar. Por favor, ajustar com o cliente.')
                                else:
                                    if quantia == n:
                                        print('Processando Compra!')
                                        troco = quantia - n
                                        print('Compra finalizada em dinehiro. Caixa Encerrado!')
                                        return nota_fiscal1(troco)
                                    else:
                                        print('Processando Compra!')
                                        troco = quantia - n
                                        print('Compra finalizada em dinehiro. Caixa Encerrado!')
                                        return nota_fiscal1(troco)
                            except ValueError:
                                print('Operação Inválida.')
                    elif forma == 2:
                        quantia = n
                        print('Processando Compra!')
                        troco = quantia - n
                        print('Compra finalizada no débito. Caixa Encerrado!')
                        return nota_fiscal1(troco)
                    else:
                        while True:
                            try:
                                parcelas = int(input('Quantas parcelas a serem feitas?\n[1] 2x no crédito\n[2] 3x no crédito\nDigite a opção: '))
                                if parcelas < 1 or parcelas > 2:
                                    print('Opção Inválida.')
                                else:
                                    if parcelas == 1:
                                        valor_parcela = float(f'{(n / 2):.2f}')
                                        return nota_fiscal2(valor_parcela)
                                    else:
                                        valor_parcela = float(f'{(n / 3):.2f}')
                                        return nota_fiscal3(valor_parcela)
                            except ValueError:
                                print('Operação Inválida.')
            except ValueError:
                print('Operação Inválida.')
    else:
        while True:
            try:
                forma = int(input('Qual a forma de pagamento?\n[1] Dinheiro\n[2] Débito\nDigite a opção: '))
                if 0 <= forma > 3:
                    print('Forma de pagamneto inválida.')
                else:
                    if forma == 1:
                        while True:
                            try:
                                quantia = float(input('Qual foi o valor recebido em dinheiro? R$'))
                                if quantia <= 0:
                                    print('Valor Inválido.')
                                elif quantia < n:
                                    print('Valor recebido é menor que o valor a pagar. Por favor, ajustar com o cliente.')
                                else:
                                    if quantia == n:
                                        print('Processando Compra!')
                                        troco = quantia - n
                                        print('Compra finalizada em dinehiro. Caixa Encerrado!')
                                        return nota_fiscal1(troco)
                                    else:
                                        print('Processando Compra!')
                                        troco = quantia - n
                                        print('Compra finalizada em dinehiro. Caixa Encerrado!')
                                        return nota_fiscal1(troco)
                            except ValueError:
                                print('Operação Inválida.')
                    else:
                        print('Processando Compra!')
                        quantia = n
                        troco = quantia - n
                        print('Compra finalizada no débito. Caixa Encerrado!')
                        return nota_fiscal1(troco)
            except ValueError:
                print('Operação Inválida.')


while True:
    compra = pagamento(caixa_supermercado())
    pagar = forma_de_pagamento(compra)'''

#10. O Departamento Estadual de Meteorologia lhe contratou para desenvolver um programa que leia 
# um conjunto indeterminado de temperaturas, e informe ao final a menor e a maior temperaturas informadas, 
# bem como a média das temperaturas.

'''def temperatura():
    while True:
        try:
            temp = float(input('Digite a temperatura aferida (°C): '))
            if not temp:
                print('Temperatura Indefinida.')
            else:
                print('Temperatura Cadastrada.')
                return temp
        except ValueError:
            print('Operação Inválida.')


def validacao_de_continuidade():
    while True:
        r = str(input('Deseja adicionar outra temperatura? [S/N] ')).strip().upper()
        if r not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Operação Inválida.')
        else:
            return r
        

def analise_temp(lst):
    print(f'As temperaturas cadastradas foram: {'°C, '.join(map(str, lst))}°C.')
    print(f'A maior temperatura registrada foi de: {max(lst)}°C.')
    print(f'A menor temperatura registrada foi de: {min(lst)}°C.')
    print(f'A média de temperatura foi de: {sum(lst) / len(lst):.1f}°C.')


temperaturas = []
while True:
    temp = temperatura()
    temperaturas.append(temp)
    r = validacao_de_continuidade()
    if r in ['NAO', 'NÃO', 'N']:
        break
analise_temp(temperaturas)'''

#11. Uma academia deseja fazer um senso entre seus clientes para descobrir o mais alto, o mais baixo, 
# o mais gordo e o mais magro, para isto você deve fazer um programa que pergunte a cada um dos clientes da academia 
# seu código, sua altura e seu peso. O final da digitação de dados deve ser dada quando o usuário digitar 0 (zero) 
# no campo código. Ao encerrar o programa também deve ser informados os códigos e valores do clente mais alto, 
# do mais baixo, do mais gordo e do mais magro, além da média das alturas e dos pesos dos clientes.

'''def nome_aluno():
    while True:
        nome = str(input('Digite o nome do aluno: ')).strip().title()
        if nome == '':
            print('Nome Inválido.')
        elif any(c.isdigit() for c in nome):
            print('Não pode haver números no nome a ser cadastrado.')
        else:
            print('Nome Cadastrado.')
            return nome
        
def altura_aluno():
    while True:
        try:
            altura = float(input('Digite a altura do aluno: '))
            if altura <= 0 or altura > 2.50:
                print('Altura fora do escopo do programa.')
            else:
                print('Altura Cadastrada.')
                return altura
        except ValueError:
            print('Operação Inválida.')

def peso_aluno():
    while True:
        try:
            peso = float(input('Digite o peso do aluno: '))
            if peso <= 15.0 or peso > 150.0:
                print('Peso fora do escopo do programa.')
            else:
                print('Peso Cadastrado.')
                return peso
        except ValueError:
            print('Operação Inválida.')

def validacao_de_continuidade():
    while True:
        r = str(input('Deseja cadastrar outro aluno? [S/N] ')).strip().upper()
        if r not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Operação Inválida.')
        else:
            return r

def senso_academia(lst):
    nome = []
    altura = []
    peso = []
    for i, j in enumerate(lst):
        for k, v in j.items():
            print(f'Aluno {k}: {v['Altura']}m e {v['Peso']}kg.')
            nome.append(k)
            altura.append(v['Altura'])
            peso.append(v['Peso'])
    aluno_alto = [max(altura), nome[altura.index(max(altura))]]
    aluno_baixo = [min(altura), nome[altura.index(min(altura))]]
    aluno_gordo = [max(peso), nome[peso.index(max(peso))]]
    aluno_magro = [min(peso), nome[peso.index(min(peso))]]
    media_altura = float(f'{(sum(altura) / len(altura)):.2f}')
    media_peso = float(f'{(sum(peso) / len(peso)):.1f}')
    print(f'O aluno mais alto registrado é {aluno_alto[1]} com {aluno_alto[0]}m.')
    print(f'O aluno mais baixo registrado é {aluno_baixo[1]} com {aluno_baixo[0]}m.')
    print(f'O aluno mais pesado registrado é {aluno_gordo[1]} com {aluno_gordo[0]}kg.')
    print(f'O aluno mais leve registrado é {aluno_magro[1]} com {aluno_magro[0]}kg.')
    print(f'A média de altura da academia é de: {media_altura}m.')
    print(f'A média de peso da academia é de: {media_peso}kg.')
    

dados = []
while True:
    nome = nome_aluno()
    altura = altura_aluno()
    peso = peso_aluno()
    dados.append({nome: {'Altura': altura, 'Peso': peso}})
    r = validacao_de_continuidade()
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado.')
        break
senso_academia(dados)'''

#12. Um funcionário de uma empresa recebe aumento salarial anualmente: Sabe-se que:
#Esse funcionário foi contratado em 1995, com salário inicial de R$ 1.000,00;
#Em 1996 recebeu aumento de 1,5% sobre seu salário inicial;
#A partir de 1997 (inclusive), os aumentos salariais sempre correspondem ao dobro do percentual do ano anterior. 
#Faça um programa que determine o salário atual desse funcionário. Após concluir isto, 
#altere o programa permitindo que o usuário digite o salário inicial do funcionário.

'''from datetime import date
def aumento_salarial():
    ano_atual = date.today().year
    ano0 = 1995
    taxa = 0.015
    while True:
        try:
            salário = float(input('Qual era o seu salário quando foi contratado?\nR$'))
            if salário < 600:
                print('Salário abaixo do escopo do programa.')
            else:
                print('Salário Cadastrado.')
                break
        except ValueError:
            print('Operação Inválida.')
    for ano in range(ano0, ano_atual + 1):
        if ano == 1995:
            print(f'Seu salário em {ano} era de R${salário:.2f}.')
        elif ano == 1996:
            salário *= (1 + taxa)
            print(f'No ano {ano}, você recebeu um aumento de {taxa * 100:.2f}%.')
            print(f'Seu salário em {ano} era de R${salário:.2f}.')
        else:
            salário *= (1 + taxa)
            taxa *= 2
            print(f'No ano {ano}, você recebeu um aumento de {taxa * 100:.2f}%.')
            print(f'Seu salário em {ano} era de R${salário:2f}.')


salário = aumento_salarial()'''

#13. Foi feita uma estatística em cinco cidades brasileiras para coletar dados sobre acidentes de trânsito. 
# Foram obtidos os seguintes dados:
#Código da cidade;
#Número de veículos de passeio (em 1999);
#Número de acidentes de trânsito com vítimas (em 1999). 
#Deseja-se saber:
#Qual o maior e menor índice de acidentes de transito e a que cidade pertence;
#Qual a média de veículos nas cinco cidades juntas;
#Qual a média de acidentes de trânsito nas cidades com menos de 2.000 veículos de passeio.

'''def coleta_de_dados():
    while True:
        try:
            code = int(input('Digite o código da cidade: '))
            if code <= 0:
                print('Código Inválido.')
            else:
                print('Código Cadastrado.')
                break
        except ValueError:
            print('Operação Inválida.')
    while True:
        try:
            veic = int(input('Digite o número de veículos da cidade: '))
            if veic <= 0:
                print('Número de veículos inválido.')
            else:
                print('Número de veículos cadastrado.')
                break
        except ValueError:
            print('Operação Inválida.')
    while True:
        try:
            acidente = int(input('Digite o número de acidentes de trânsito com vítimas: '))
            if acidente < 0:
                print('Número Inválido.')
            else:
                print('Número de acidentes cadastrado.')
                break
        except ValueError:
            print('Operação Inválida.')
    cidade = ((code, veic, acidente))
    return cidade

def validacao_de_continuidade():
    while True:
        r = str(input('Deseja cadastrar outra cidade? [S/N] ')).strip().upper()
        if r not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Resposta Inválida.')
        else:
            return r
        
def indice_acidentes(lst):
    codigo = []
    indice = []
    for i, v in enumerate(lst):
        codigo.append(v[0])
        indice.append((v[2] / v[1]) * 100)
    indice_maior = (max(indice), codigo[indice.index(max(indice))])
    indice_menor = (min(indice), codigo[indice.index(min(indice))])
    print(f'A cidade com maior índice de acidentes é: Cidade {indice_maior[1]} com {indice_maior[0]:.2f} acidentes a cada 100 habitantes.')
    print(f'A cidade com menor índice de acidentes é: Cidade {indice_menor[1]} com {indice_menor[0]:.2f} acidentes a cada 100 habitantes.')

def media_veiculos(lst):
    frota = []
    for i, v in enumerate(lst):
        frota.append(v[1])
    print(f'A média de veículos das cidades é de: {sum(frota) / len(frota):.1f} carros.')

def media_acidente_menos2000(lst):
    acidente = []
    for i, v in enumerate(lst):
        if v[1] < 2000:
            acidente.append(v[2])
    print(f'A média de acidentes nas cidades com menos de 2000 veículos é de: {sum(acidente) / len(acidente):.1f} acidentes.')
    
        
dados = []
while True:
    cidade = coleta_de_dados()
    dados.append(cidade)
    r = validacao_de_continuidade()
    if r in ['NAO', 'NÃO', 'N']:
        break
indice_acidentes(dados)
media_veiculos(dados)
media_acidente_menos2000(dados)'''

#14. Supondo que a população de um país A seja da ordem de 80000 habitantes com uma taxa anual de crescimento de 3% 
# e que a população de B seja 200000 habitantes com uma taxa de crescimento de 1.5%. 
# Faça um programa que calcule e escreva o número de anos necessários 
# para que a população do país A ultrapasse ou iguale a população do país B, mantidas as taxas de crescimento.

'''from datetime import date

def calcuclo_de_crescimento(w, x, y, z):
    ano_atual = date.today().year
    ano_final = ano_atual
    while w < y:
        w *= 1 + x
        y *= 1 + z
        ano_final += 1
        print(f'No ano {ano_final}:')
        print(f'População A: {int(w)} habitantes.')
        print(f'População B: {int(y)} habitantes.')


popA = 80000
taxaA = 0.03
popB = 200000
taxaB = 0.015
calcuclo_de_crescimento(popA, taxaA, popB, taxaB)'''

#15. Faça um programa que receba o valor de uma dívida e mostre uma tabela com os seguintes dados: 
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

'''def valor_divida():
    while True:
        try:
            valor = float(input('Qual o valor da sua dívida?\nR$'))
            if valor < 1000:
                print('Valor abaixo do mínimo do programa.')
            else:
                print('Valor da dívida cadastrado.')
                return valor
        except ValueError:
            print('Operação Inválida.')

def divida_parcelas(w):
    QuantParcel = [1, 3, 6, 9, 12]
    JurosParcel = [0, 0.1, 0.15, 0.2, 0.25]
    print('Em quantas vezes você pretende parcelar a dívida?')
    print(f'{'Valor da Dívida':<20}{'Valor do Juros':<20}{'Quantidade de Parcelas':<25}{'Valor da Parcela':<20}')
    for q, j in zip(QuantParcel, JurosParcel):
        print(f'R${w * (1 + j):<18,.2f}R${w * j:<18,.2f}{q:<25}R${w * (1 + j) / q:<20,.2f}')
    while True:
        try:
            parcelas = int(input('Digite a opção correspondente ao número de parcelas: '))
            if parcelas not in QuantParcel:
                print('Quantidade de parcelas inválida.')
            else:
                print('Quantidade de parcelas cadastrada.')
                return parcelas
        except ValueError:
            print('Operação Inválida.')


valor = valor_divida()
parcelas = divida_parcelas(valor)'''

#16. Faça um programa que leia uma quantidade indeterminada de números positivos e conte quantos deles 
# estão nos seguintes intervalos: [1-25], [26-50], [51-75] e [76-100]. 
# A entrada de dados deverá terminar quando for lido o número zero.

'''def leitura_de_numeros():
    numeros = []
    while True:
        try:
            num = int(input('Digite quantos números você quiser no intervalo de 1 a 100 (digite 0 para encerrar):\n'))
            if num == 0:
                print('Programa Encerrado!')
                return numeros
            elif num < 1 or num > 100:
                print('Número fora do escopo do programa.')
            else:
                print('Número Cadastrado.')
                numeros.append(num)
        except ValueError:
            print('Operação Inválida.')


def analise_dos_numeros(lst):
    p1_25 = []
    p26_50 = []
    p51_75 = []
    p76_100 = []
    for x in lst:
        if x >= 1 and x <= 25:
            p1_25.append(x)
        elif x >= 26 and x <= 50:
            p26_50.append(x)
        elif x >= 51 and x <= 75:
            p51_75.append(x)
        else:
            p76_100.append(x)
    return p1_25, p26_50, p51_75, p76_100


numeros = leitura_de_numeros()
p1_25, p26_50, p51_75, p76_100 = analise_dos_numeros(numeros)
print(p1_25)
print(p26_50)
print(p51_75)
print(p76_100)'''

#17. O cardápio de uma lanchonete é o seguinte:
#Especificação   Código  Preço
#Cachorro Quente 100     R$ 1,20
#Bauru Simples   101     R$ 1,30
#Bauru com ovo   102     R$ 1,50
#Hambúrguer      103     R$ 1,20
#Cheeseburguer   104     R$ 1,30
#Refrigerante    105     R$ 1,00
#Faça um programa que leia o código dos itens pedidos e as quantidades desejadas. 
#Calcule e mostre o valor a ser pago por item (preço * quantidade) e o total geral do pedido. 
#Considere que o cliente deve informar quando o pedido deve ser encerrado.

"""tabela_preço = {100: ('Cachorro Quente', 1.20),
                101: ('Bauru Simples', 1.30),
                102: ('Bauru com Ovo', 1.50),
                103: ('Hambúrguer', 1.20),
                104: ('Cheeseburguer', 1.30),
                105: ('Refrigerante', 1.00)}


def pedidos():
    items = []
    while True:
        while True:
            try:
                pedido = int(input('''Faça seu pedido aqui (digite 99 para encerrar):
Produto:         Código:  Preço:
Cachorro Quente  100      R$ 1,20
Bauru Simples    101      R$ 1,30
Bauru com ovo    102      R$ 1,50
Hambúrguer       103      R$ 1,20
Cheeseburguer    104      R$ 1,30
Refrigerante     105      R$ 1,00
Digite o código do produto: '''))
                if pedido < 100 or pedido > 105:
                    print('Código Inválido.')
                else:
                    print('Código Cadastrado.')
                    break
            except ValueError:
                print('Operação Inválida.')
        while True:
            try:
                quant = int(input('Digite a quantidade que deseja: '))
                if quant <= 0:
                    print('Quantidade Inválida.')
                else:
                    print('Quantidade Cadastrada.')
                    break
            except ValueError:
                print('Operação Inválida.')
        items.append((pedido, quant))
        while True:
            r = str(input('Deseja adicionar mais itens? [S/N] ')).strip().upper()
            if r in ['S', 'SIM']:
                break                  
            elif r in ['N', 'NÃO', 'NAO']:
                return items           
            else:
                print('Operação Inválida.')
    

def nota_fiscal(lst, dic):
    print('=' * 50)
    print('Você pediu:')
    total = 0
    for i, j in enumerate(lst):
        codigo, quantidade = j[0], j[1]
        nome, preco = dic[codigo]
        subtotal = quantidade * preco
        total += subtotal
        print(f'{i + 1}: {quantidade} x {nome} — R${preco:.2f} = R${subtotal:.2f}')
    print('=' * 50)
    print(f'Total: R${total:.2f}')
    print('=' * 50)


items = pedidos()
nota_fiscal(items, tabela_preço)"""

#18. Desenvolver um programa para verificar a nota do aluno em uma prova com 10 questões, 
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
            10: 'A'}


def gabarito_aluno_prova():
    gabarito_aluno = []
    for x in range(1, 11):
        while True:
            resposta = str(input(f'Digite a resposta da {x}ª questão: ')).strip().upper()
            if resposta not in ['A', 'B', 'C', 'D', 'E']:
                print('Resposta Inválida, tente novamente.')
            else:
                print('Resposta cadastrada no sistema.')
                break
        if resposta == gabarito[x]:
            gabarito_aluno.append((x, resposta, 'Correta'))
        else:
            gabarito_aluno.append((x, resposta, 'Errada'))
    return gabarito_aluno
        

def validacao_de_continuidade():
    while True:
        r = str(input('Deseja corrigir outra prova de aluno? [S/N] ')).strip().upper()
        if r not in ['SIM', 'S', 'NÃO', 'NAO', 'N']:
            print('Operação Inválida.')
        else:
            return r


def nota_aluno(lst):
    nota = 0
    for i, v in enumerate(lst):
        if v[2] == 'Correta':
            nota += 1
    print(f'Você acertou {nota} de 10 questões.')
    print(f'Sua nota é: {nota:.1f}')


while True:
    gabarito_aluno = gabarito_aluno_prova()
    print('Prova Corrigida!!')
    for i, v in enumerate(gabarito_aluno):
        print(f'{v[0]}ª questão: {v[1]} - {v[2]}')
    nota_aluno(gabarito_aluno)
    r = validacao_de_continuidade()
    if r in ['NÃO', 'NAO', 'N']:
        print('Correção Encerrada.')
        break
    else:
        gabarito_aluno.clear()'''

#19. Em uma competição de salto em distância cada atleta tem direito a cinco saltos. 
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

'''def cadastro_atleta():
    while True:
        atleta = str(input('Digite o nome do atleta a ser cadastrado:\n')).strip().title()
        if atleta == '':
            print('Nome Inválido.')
        elif any(c.isdigit() for c in atleta):
            print('Nome do atleta não pode conter números.')
        else:
            print('Nome Cadastrado.')
            return atleta


def saltos_atleta():
    saltos = []
    for x in range(5):
        while True:
            try:
                salto = float(input(f'Digite o {x + 1}º salto registrado do atleta: '))
                if salto < 0 or salto > 8.0:
                    print('Registro fora do escopo do programa.')
                else:
                    print('Salto Registrado.')
                    saltos.append(salto)
                    break
            except ValueError:
                print('Operação Inválida.')
    return saltos


def resultado_final(dic):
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


def validacao_de_continuidade():
    while True:
        r = str(input('Deseja cadastrar outro atleta? [S/N]\n')).strip().upper()
        if r not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Operação Inválida.')
        else:
            return r


resultado = {}
while True:
    atleta = cadastro_atleta()
    print()
    saltos = saltos_atleta()
    print()
    resultado[atleta] = saltos
    resultado_final(resultado)
    print()
    resultado.clear()
    r = validacao_de_continuidade()
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado.')
        break'''

#20. Faça um programa que mostre os n termos da Série a seguir:
#  S = 1/1 + 2/3 + 3/5 + 4/7 + 5/9 + ... + n/m. 
#Imprima no final a soma da série.

'''def pedindo_termo():
    while True:
        try:
            termo = int(input('Digite quantos termos da soma de frações você quer: '))
            if termo <= 0:
                print('Termo Inválido.')
            else:
                print('Termo Cadastrado.')
                return termo
        except ValueError:
            print('Operação Inválida.')


def calcular_soma_n_termos(n):
    soma = 0
    termos = []
    for x in range(1, n + 1):
        numerador = x
        denominador = 2 * x - 1
        termo = numerador / denominador
        soma += termo
        termos.append(f'{numerador}/{denominador}')
    final = f'{' + '.join(map(str, termos))} = {soma:.2f}'
    return final


def validacao_de_continuidade():
    while True:
        r = str(input('Deseja pedir outra soma de termos? [S/N]\n')).strip().upper()
        if r not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Resposta Inválida.')
        elif r in ['SIM', 'S']:
            print('Vamos Novamente!')
            return r
        else:
            return r
        

while True:
    termo = pedindo_termo()
    soma = calcular_soma_n_termos(termo)
    print(soma)
    r = validacao_de_continuidade()
    if r in ['NAO', 'NÃO', 'N']:
        print('Programa Encerrado.')
        break'''

#21. Foram anotadas as idades e alturas de 30 alunos. 
# Faça um Programa que determine quantos alunos com mais de 13 anos possuem altura inferior à média de altura desses alunos.

'''def dados_alunos():
    idades = []
    alturas = []
    for x in range(1, 31):
        while True:
            try:
                idade = int(input(f'Digite a idade do {x}º aluno: '))
                if idade < 10 or idade > 18:
                    print('Idade fora do escopo do programa.')
                else:
                    print('Idade Cadastrada.')
                    idades.append(idade)
                    break
            except ValueError:
                print('Operação Inválida.')
        while True:
            try:
                altura = float(input(f'Digite a altura do {x}º aluno: '))
                if altura < 0.5 or altura > 2.5:
                    print('Altura fora do escopo do programa.')
                else:
                    print('Altura Cadastrada.')
                    alturas.append(altura)
                    break
            except ValueError:
                print('Operação Inválida.')
    dados = list(zip(idades, alturas))
    return dados


def analise_dados_alunos(lst):
    soma_altura = 0
    for i, v in enumerate(lst):
        soma_altura += v[1]
    media = soma_altura / len(lst)
    count = 0
    for i, v in enumerate(lst):
        if v[0] > 13 and v[1] > media:
            count += 1
    print(f'Ao todo, {count} aluno(s) com mais de 13 anos tem altura maior que a média aferida de: {media:.2f}m.')


alunos = dados_alunos()
analise_dados_alunos(alunos)'''

#22. Faça um programa que receba a temperatura média de cada mês do ano e armazene-as em uma lista. 
# Após isto, calcule a média anual das temperaturas e mostre todas as temperaturas acima da média anual, 
# e em que mês elas ocorreram (mostrar o mês por extenso: 1 – Janeiro, 2 – Fevereiro, . . . ).

'''def dados_temperaturas_mes():
    mês = {}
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
    return ano


def analise_temperaturas(lst):
    temp = []
    for i, v in enumerate(lst):
        for t in v.values():
            temp.append(t)
    media = sum(temp) / len(temp)
    print(f'A média anual de temperaturas foi de: {media:.1f}°C.')
    print('Os meses em que a temperatura foi maior que a média anual foram:')
    for i, j in enumerate(lst):
        for k, v in j.items():
            if v > media:
                print(f'{k}: {v}°C.')


temperaturas_mensais = dados_temperaturas_mes()
analise_temperaturas(temperaturas_mensais)'''

#23. Utilizando listas faça um programa que faça 5 perguntas para uma pessoa sobre um crime. As perguntas são:
#"Telefonou para a vítima?"
#"Esteve no local do crime?"
#"Mora perto da vítima?"
#"Devia para a vítima?"
#"Já trabalhou com a vítima?"
#O programa deve no final emitir uma classificação sobre a participação da pessoa no crime. 
#Se a pessoa responder positivamente a 2 questões ela deve ser classificada como "Suspeita", entre 3 e 4 como "Cúmplice" e 5 como "Assassino". 
#Caso contrário, ele será classificado como "Inocente".

'''def interrogatório():
    respostas = []
    while True:
        resposta1 = str(input('1ª Pergunta: Telefonou para a vítima? [S/N] ')).strip().upper()
        if resposta1 not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Resposta Inválida. Responda Sim ou Não.')
        else:
            if resposta1 in ['SIM', 'S']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 1': 'Sim'})
                break
            elif resposta1 in ['NAO', 'NÃO', 'N']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 1': 'Não'})
                break
    while True:
        resposta2 = str(input('2ª Pergunta: Esteve no local do crime? [S/N] ')).strip().upper()
        if resposta2 not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Resposta Inválida. Responda Sim ou Não.')
        else:
            if resposta2 in ['SIM', 'S']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 2': 'Sim'})
                break
            elif resposta2 in ['NAO', 'NÃO', 'N']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 2': 'Não'})
                break
    while True:
        resposta3 = str(input('3ª Pergunta: Mora perto da vítima? [S/N] ')).strip().upper()
        if resposta3 not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Resposta Inválida. Responda Sim ou Não.')
        else:
            if resposta3 in ['SIM', 'S']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 3': 'Sim'})
                break
            elif resposta3 in ['NAO', 'NÃO', 'N']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 3': 'Não'})
                break
    while True:
        resposta4 = str(input('4ª Pergunta: Devia para a vítima? [S/N] ')).strip().upper()
        if resposta4 not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Resposta Inválida. Responda Sim ou Não.')
        else:
            if resposta4 in ['SIM', 'S']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 4': 'Sim'})
                break
            elif resposta4 in ['NAO', 'NÃO', 'N']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 4': 'Não'})
                break
    while True:
        resposta5 = str(input('5ª Pergunta: Já trabalhou com a vítima? [S/N] ')).strip().upper()
        if resposta5 not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Resposta Inválida. Responda Sim ou Não.')
        else:
            if resposta5 in ['SIM', 'S']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 5': 'Sim'})
                break
            elif resposta5 in ['NAO', 'NÃO', 'N']:
                print('Resposta Cadastrada.')
                respostas.append({'Pergunta 5': 'Não'})
                break
    return respostas


def análise_respostas(lst):
    print(f'{'Pessoas':<16}{'Sim':<8}{'Status'}')
    print('-' * 30)
    for i, j in enumerate(lst):
        sim = sum(1 for r in j if 'Sim' in r.values())
        if sim <= 1:
            status = 'Inocente'
        elif sim == 2:
            status = 'Suspeito'
        elif sim <= 4:
            status = 'Cúmplice'
        else:
            status = 'Assassino'
        print(f'Pessoa {i + 1:<10}{sim:<6}{status}')
        

while True:
    try:
        pessoas = int(input('Quantas pessoas serão interrogadas? '))
        if pessoas <= 0:
            print('Número de pessoas inválido.')
        else:
            print('Número Cadastrado.')
            break
    except ValueError:
        print('Operação Inválida.')


suspeitos = []
for x in range(pessoas):
    print(f'{x + 1}ª Pessoa:')
    investigação = interrogatório()
    suspeitos.append(investigação)
    print()


análise_respostas(suspeitos)'''

#24. Faça um programa que leia um número indeterminado de valores, correspondentes a notas, 
# encerrando a entrada de dados quando for informado um valor igual a -1 (que não deve ser armazenado). Após esta entrada de dados, faça:
#Mostre a quantidade de valores que foram lidos;
#Exiba todos os valores na ordem em que foram informados, um ao lado do outro;
#Exiba todos os valores na ordem inversa à que foram informados, um abaixo do outro;
#Calcule e mostre a soma dos valores;
#Calcule e mostre a média dos valores;
#Calcule e mostre a quantidade de valores acima da média calculada;
#Calcule e mostre a quantidade de valores abaixo de sete;
#Encerre o programa com uma mensagem;

'''def recebendo_notas():
    notas = []
    a = 101
    while True:
        while True:
            try:
                nota = float(input(f'Digite uma nota de 0 a 10 (digite {a} para terminar): '))
                if nota == a:
                    print('Programa Encerrado.')
                    break
                elif 0 <= nota <= 10:
                    print('Nota Cadastrada.')
                    notas.append(nota)
                    break
                else:
                    print('Nota Inválida.')
            except ValueError:
                print('Operação Inválida.')

        r = validacao_de_continuidade()
        if r in ['NAO', 'NÃO', 'N']:
            return notas
        

def validacao_de_continuidade():
    while True:
        r = str(input('Deseja cadastrar outra nota? [S/N] ')).strip().upper()
        if r not in ['SIM', 'S', 'NAO', 'NÃO', 'N']:
            print('Resposta Inválida. Digite Sim ou Não.')
        else:
            return r       


def analise_notas(lst):
    print(f'As notas cadastradas foram: {', '.join(map(str, lst))}')
    lst.reverse()
    print('As notas na ordem reversa, uma abaixo da outra:')
    for x in lst:
        print(f'{x}')
    print(f'A soma dos valores das notas: {sum(lst):.1f}')
    media = sum(lst) / len(lst)
    print(f'A média das notas é de: {media:.1f}')
    print('Notas acima da média:')
    for y in lst:
        if y > media:
            print(f'{y}, ', end='')
    print()
    print('Notas abaixo de 7.0:')
    for z in lst:
        if z < 7.0:
            print(f'{z}, ', end='')


notas = recebendo_notas()
analise_notas(notas)'''

#25. Utilize uma lista para resolver o problema a seguir. Uma empresa paga seus vendedores com base em comissões. 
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


'''def quantidade_funcionarios():
    while True:
        try:
            quant = int(input('Digite a quantidade de funcionários para análise salarial: '))
            if quant <= 0:
                print('Quantidade Inválida.')
            else:
                print('Quantidade Cadastrada.')
                return quant
        except ValueError:
            print('Operação Inválida.')


def salario_intervalo(q):
    contadores = [0] * 9
    faixas = ['$200 - $299', '$300 - $399', '$400 - $499', '$500 - $599', '$600 - $699', '$700 - $799', '$800 - $899', 
          '$900 - $999', '$1000+']
    for x in range(q):
        while True:
            try:
                vendas = int(input(f'Qual foi o valor em vendas do {x + 1}º funcionário?\n'))
                if vendas < 0:
                    print('Valor de vendas inválido.')
                else:
                    salario = 200 + 0.09 * vendas
                    indice = min(int((salario - 200) // 100), 8)
                    contadores[indice] += 1
                    print(f'Salário Calculado: R${salario:.2f}.')
                    break
            except ValueError:
                print('Operação Inválida.')
    return contadores, faixas

            
def analise_faixas(lst, lis):
    print(f'\n{'Faixa':<15}{'Vendedores':>10}')
    print('=' * 25)
    for f, c in zip(lst, lis):
        print(f'{f:<15}{c:>10}')


funcionarios = quantidade_funcionarios()
contadores, faixas = salario_intervalo(funcionarios)
analise_faixas(faixas, contadores)'''

#26. Uma empresa de pesquisas precisa tabular os resultados da seguinte enquete feita a um grande quantidade de organizações:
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

"""def coleta_dos_votos_servidores():
    votos = [0] * 6
    servidores = ['Windows Server', 'Unix', 'Linux', 'Netware', 'Mac OS', 'Outro']
    while True:
        while True:
            try:
                voto = int(input('''Qual o melhor Sistema Operacional para uso em servidores?
[1] Windows Server
[2] Unix
[3] Linux
[4] Netware
[5] Mac OS
[6] Outro
Vote na opção que você mais concorda (0 para encerrar): '''))
                if voto == 0:
                    print('Votação Encerrada.')
                    print()
                    return votos, servidores
                elif voto >= 1 and voto <= 6:
                    print('Voto Cadastrado.')
                    indice = min(int(voto - 1), 6)
                    votos[indice] += 1
                    print()
                else:
                    print('Voto Inválido. Tente Novamente.')
                    print()
            except ValueError:
                print('Operação Inválida.')
                print()
        

def analise_votacao(lst, lis):
    print(f'{'Sistema Operacional':<15}{'Votos':>12}{'Porcentagem':>18}')
    print('=' * 50)
    for v, s in zip(lst, lis):
        print(f'{s:<15}{v:>15}{v / sum(lst) * 100:>18.2f}%')
    print('=' * 50)
    print(f'{'Total':<15}{sum(lst):>15}{'100.00%':>18}')
    print()
    max_voto = max(lst)
    print('Resultado Final:')
    print('O Sistema Operacional mais votado foi:')
    print(f'{lis[lst.index(max(lst))]}, com {max_voto} voto(s), correspondendo a {max_voto / sum(lst) * 100:.2f}% dos votos.')
    print()


votos, servidores = coleta_dos_votos_servidores()
analise_votacao(votos, servidores)"""

#27. As Organizações Tabajara resolveram dar um abono aos seus colaboradores em reconhecimento ao bom resultado alcançado durante 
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

'''def coloeta_de_dados_salariais():
    salarios = []
    abonos = []
    while True:
        try:
            salario = int(input('Digite o salário do funcionário (0 para encerrar): '))
            if salario == 0:
                print('Programa Encerrado.')
                return salarios, abonos
            elif salario < 0 or salario > 0 and salario < 100:
                print('Valor de salário inválido. Tente Novamente.')
            else:
                if salario >= 500:
                    print('Salário Cadastrado.')
                    salarios.append(salario)
                    abono = int(salario * 0.2)
                    abonos.append(abono)
                elif salario >= 100 and salario < 500:
                    print('Salário Cadastrado.')
                    salarios.append(salario)
                    abono = 100
                    abonos.append(abono)
        except ValueError:
            print('Operação Inválida.')


def analise_abonos_salariais(lst, lis):
    print('=' * 50)
    print(f'{'ORGANIZAÇÕES TABAJARA':^50}')
    print('=' * 50)
    print(f'{'Projeção de Gastos com Abono:':^50}')
    print('=' * 50)
    for i, j in enumerate(lst):
        print(f'Salário do {i + 1}º funcionário: R${j:.2f}')
    print()
    print(f'{'Salário:':<17}{'Abono:':<15}')
    for s, a in zip(lst, lis):
        print(f'R${s:<15.2f}{f'R${a:.2f}':<15}')
    print()
    print(f'Foram processados {len(lst)} colaboradores.')
    print(f'Total gasto com abono: R${sum(lis):.2f}')
    print(f'Valor mínimo pago a {lis.count(100)} colaboradores.')
    print(f'Maior valor de abono foi de: R${max(lis):.2f}')
    

salarios, abonos = coloeta_de_dados_salariais()
analise_abonos_salariais(salarios, abonos)'''

#28. Faça um programa que carregue uma lista com os modelos de cinco carros (exemplo de modelos: FUSCA, GOL, VECTRA etc). 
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
# 5 - corsa           -   14.5 -   69.0 litros - R$ 155.17
#O menor consumo é do corsa

'''carros = ['Fusca', 'Gol', 'Uno', 'Vectra', 'Corsa']
autonomia = [7, 10, 12.5, 9, 14.5]


def tabela_carros_autonomia(lst, lis):
    print('=' * 65)
    print(f'{'Comparativo de Consumo de Combustível':^50}')
    print('=' * 65)
    for i, (c, a) in enumerate(zip(lst, lis)):
        print(f'Veículo {i + 1}')
        print(f'Nome: {c}.')
        print(f'Km/L: {a}km/l.')
    print()
    print('Relatório Final:')
    print(f'{'Nº':<2}{'-':^3}{'Nome':<8}{'-':^3}{'Km/L':^12}{'-' :^3}{'Autonomia em 1000Km':>18}{'-':^5}{'Custo':<8}')
    print('=' * 65)
    for i, (c, a) in enumerate(zip(lst, lis)):
        print(f'{i + 1:<2}{'-':^3}{c:<8}{'-':^3}{a:>6.1f}{'Km/L':<6}{'-' :^3}{1000/a:>9.1f} {'litros':<9}{'-':^5}{f'R${(1000/a)*6.5:.2f}':>8}')
    print('=' * 65)
    print(f'A maior autonomia foi de {max(autonomia)}Km/L, e pertence ao veículo {carros[autonomia.index(max(autonomia))]}.')
    print(f'A menor autonomia foi de {min(autonomia)}Km/L, e pertence ao veículo {carros[autonomia.index(min(autonomia))]}.')


tabela_carros_autonomia(carros, autonomia)'''

#29. A ACME Inc., uma empresa de 500 funcionários, está tendo problemas de espaço em disco no seu servidor de arquivos. 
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


def analise_dados_servidor(dic):
    print(f'{'ACME Inc.':<20}{'Uso do espaço no servidor pelos usuários':<40}')
    print('=' * 60)
    print(f'{'Nº':<3}{'-':<2}{'Usuário':<10}{'-':<2}{'Espaço Utilizado':^21}{'-':<2}{'Porcentagem de uso':>20}')
    print('-' * 60)
    for i, (k, v) in enumerate(dic.items()):
        print(f'{i + 1:<3}{'-':<2}{k:<10}{'-':<2}{v * 10**-6:>12.2f}{' MB':<9}{'-':<2}{v / (sum(dic.values())) * 100:>12.2f}{' %':<7}')
    print('=' * 60)
    print()
    print(f'Espaço Total Ocupado: {sum(dic.values()) * 10**-6:.2f} MB.')
    print(f'Espaço Médio Ocupado: {sum(dic.values()) * 10**-6 / len(dic):.2f} MB.')


analise_dados_servidor(usuários)'''

#30. Escreva um programa para armazenar uma agenda de telefones em um dicionário. Cada pessoa pode ter um ou mais telefones e a chave do 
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

"""agenda_telefônica = {}

def agenda_inicio():
    print('=' * 45)
    print(f'{'Bem Vindo(a) a sua Agenda Telefônica!!!':^30}')
    print('=' * 45)
    while True:
        try:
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
                return ação
        except ValueError:
            print('Ação Inválida.')


def incluirNovoNome(dic):
    while True:
        nome = str(input('Digite o nome do contato a ser incluído: ')).strip().title()
        if not nome:
            print('Nome Inválido.')
        elif not any(n.isalpha() for n in nome):
            print('Nome deve conter ao menos uma letra.')
        elif nome in dic:
            print('Contato já existe. Use "Incluir Telefone" para editar.')
        else:
            print('Nome salvo com sucesso!')
            tel1 = validarTelefone('Telefone (formato (99)99999-9999): \n')
            while True:
                r = str(input('Deseja adicionar um segundo telefone? [S/N] ')).strip().upper()
                if not r or r not in ['SIM', 'S', 'N', 'NÃO', 'NAO']:
                    print('Resposta Inválida.')
                elif r in ['SIM', 'S']:
                    tel2 = validarTelefone('Telefone (formato (99)99999-9999): \n')
                    break
                elif r in ['NAO', 'NÃO', 'N']:
                    tel2 = 'Não Cadastrado.'
                    break
            dic[nome] = {'Tel1': tel1, 'Tel2': tel2}
            print('Contato salvo com sucesso!')
            return


def incluirTelefone(dic):
    for i, (k, v) in enumerate(dic.items()):
        print(f'{i + 1}. {k}: {v['Tel1']} | {v['Tel2']}')
    while True:
        try:
            print()
            opção = int(input('Qual contato você deseja mudar/adicionar telefone? (0 para adicionar um novo contato) \n'))
            if opção > len(dic) or opção < 0:
                print('Contato Inexistente.')
            elif opção == 0:
                incluirNovoNome(dic)
                return
            else:
                contato_sel = opção - 1
                for i, (k, v) in enumerate(dic.items()):
                    if contato_sel == i:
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
                                    novo_tel = validarTelefone(f'Novo {chave} (formato (99)99999-9999): \n')
                                    if novo_tel:
                                        tel_sel[chave] = novo_tel
                                        print('Telefone atualizado com sucesso!')
                                        break
                                break    
                        except ValueError:
                            print('Opção Inválida.')
                break
        except ValueError:
            print('Contato Inexistente.')


def excluirTelefone(dic):
    for i, (k, v) in enumerate(dic.items()):
        print(f'{i + 1}. {k}: {v["Tel1"]} | {v['Tel2']}')
    while True:
        print()
        try:
            opc = int(input('Qual contato você deseja excluir um telefone? \n'))
            if opc > len(dic) or opc <= 0:
                print('Contato Inexistente.')
            else:
                print()
                contact_sel = opc - 1
                for i, (k, v) in enumerate(dic.items()):
                    if contact_sel == i:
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
                                if tele_sel['Tel2'] == 'Não Cadastrado.':
                                    del dic[nom_sel]
                                    break
                                else:
                                    tele_sel['Tel1'] = tele_sel['Tel2']
                                    tele_sel['Tel2'] = 'Não Cadastrado.'
                                    print('Tel1 excluído. Tel2 promovido para Tel1')
                                    print()
                                    break
                            elif sele == 2:
                                if tele_sel['Tel2'] == 'Não Cadastrado.':
                                    print('Tel2 não está cadastrado neste contato.')
                                    print()
                                else:
                                    tele_sel['Tel2'] = 'Não Cadastrado.'
                                    print('Tel2 excluído com sucesso.')
                                    print()
                                break
                    except ValueError:
                        print('Opção Inválida.')
                break
        except ValueError:
            print('Opção Inválida.')


def excluirNome(dic):
    for i, (k, v) in enumerate(dic.items()):
        print(f'{i + 1}. {k}: {v["Tel1"]} | {v['Tel2']}')
    while True:
        print()
        try:
            option = int(input('Qual contato você deseja excluir permanentemente?\n'))
            if option > len(dic) or option <= 0:
                print('Contato Inexistente.')
            else:
                contact_select = option - 1
                for i, (k, v) in enumerate(dic.items()):
                    if contact_select == i:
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
                            del dic[nom_sel]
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


def consultarTelefone(dic):
    print('A sua agenda telefônica está listada abaixo:')
    for i, (k, v) in enumerate(dic.items()):
        print(f'{i + 1}. {k}: {v["Tel1"]} | {v['Tel2']}')
    print()
    return


def validarTelefone(prompt):
    while True:
        tel = str(input(prompt)).strip()
        if not tel or '-' not in tel:
            print('Número Inválido.')
        elif '(' not in tel or ')' not in tel:
            print('Número Inválido.')
        elif any(c.isalpha() for c in tel):
            print('Número de telefone não pode conter letras.')
        elif len(tel) != 14:
            print('Número Inválido.')
        else:
            return tel


while True:
    comando = agenda_inicio()
    print()
    if comando == 1:
        incluirNovoNome(agenda_telefônica)
        print()
        consultarTelefone(agenda_telefônica)
        print()
    elif comando == 2:
        if not agenda_telefônica:
            print('Sua agenda telefônica está vazia.')
            print()
        else:
            incluirTelefone(agenda_telefônica)
            print()
            consultarTelefone(agenda_telefônica)
            print()
    elif comando == 3:
        if not agenda_telefônica:
            print('Sua agenda telefônica está vazia.')
            print()
        else:
            excluirTelefone(agenda_telefônica)
            print()
            consultarTelefone(agenda_telefônica)
            print()
    elif comando == 4:
        if not agenda_telefônica:
            print('Sua agenda telefônica está vazia.')
            print()
        else:
            excluirNome(agenda_telefônica)
            print()
            consultarTelefone(agenda_telefônica)
            print()
    elif comando == 5:
        if not agenda_telefônica:
            print('Sua agenda telefônica está vazia.')
            print()
        else:
            consultarTelefone(agenda_telefônica)
    else:
        print('Programa Encerrado.')
        break"""
