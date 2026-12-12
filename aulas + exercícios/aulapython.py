#fundamentos

#algoritmo

"""passos para realizar uma ação
mais ou menos detalhado
todos os passos específicos"""

"""print("Olá Mundo")"""

#números

#int = inteiros ...-3,-2,-1,0,1,2,3...
1 #int

#float = flutuantes -3,-3.4,-2,5,6.3
1.0 #float

#complex 1+2j

#variáveis
"""x = 5 # x recebe o valor 5
y = 3.5
z = 1+2j

w = "Ana"
w = 'Ana'"""

#a-z, 0-9 e _
#altura difere de Altura, que difere de ALTURA
"""h, j, l = 1, 3, 5
print(h)
print(j)
print(l)

a = b = c = " Python"
print(a)
print(b)
print(c)

print(w+c)
print(l+j)

#strings
print("ola")
print('ola')

w = "curso de python3"
print(w)"""

"""comentários"""
"""a = oi,
hoje está chovendo
e eu estou com preguiça"""
"""print(a)"""

#métodos das strings
"""b = " beleza "
print(b.strip())

c = "Beleza"
print(c.lower())

d = "beleza"
print(d.upper())

e = "E aí,"
f = "Beleza?"
g =  e + " " + f
print(g)"""


"""#type
a = "e aí, beleza?"
b = 5
c = 3.
d = 1+2j
print(type(a))
print(type(b))
print(type(c))
print(type(d))

#casting

x = int(2)
y = int(2.8)
z = int('2')
print(x, y, z)

#float
a = float(2.3)
b = float(2)
c = float('2.3')
d = float('2')
print(a, b, c, d)

#str
t = str('s1')
r = str(2)
q = str(2.3)
print("a varável t é do tipo: ", type(t))
print("a varável r é do tipo: ", type(r))
print("a varável q é do tipo: ", type(q))"""



"""escopo de variáveis"""

"""
as variáveis globais
as variáveis locais
"""

"""x = 2
if x == 3:
    print("vamos")

#operadores aritméticos
nome_longo = 8
x = 5
y = 3"""

#operador de atribuição =

"""
operador da soma/adição +
operador da subtração -
operador da multiplicação *
operador da divisão /


"""

"""x = 3
y = 5
z = x + y
f = x - y
k = x * y
o = x / y
print(z)
print(f)
print(k)
print(o)"""

"""
operador do resto %
operador da exponenciação **
operador da divisão inteira //
"""

#operadores lógicos e o tipo boolean
"""
Em ciência da computação, boolean, ou lógico, 
é um tipo de dado primitivo que possui dois valores, 
que pode ser considerado como (0 ou 1), falso ou verdadeiro.

Chamado de boolean em homenagem a George Boole.
"""
#Tipo Boolean: True e False

"""
Operadores Lógicos

and (e)
or (ou)
not (negação)
"""

"""
Tabela Verdade
Utilizando o and
True and True = True
True and False = False
False and False = False
False and True = False

Utilizando o or
True or True = True
True or False = True
False or False = False
False or True = True
"""

#Operadores de comparação

"""
Igualdade ==
Diferença !=
Maior que >
Menor que <
Maior que ou igual a >=
Menor que ou igual a <=
"""

"""x = 3
y = 5
z = 3.0
w = 8
print(x == z)"""

#operadores de associação
"""
nome = "marcos"

operador in - x in y
operador not in - x not in y

"""

"""x = "pernambuco"
y = 'per'
print('per' not in x)"""

#condicional com IF

"""if, else e elif -> (esle if)"""

"""x = 5
y = 8

if y > x:
    print("y é maior do que x")
    print("código dentro do bloco condicional if")
print("código fora do bloco condicional")
print(y>x)"""

#else e elif
"""x = 8
y = 8

if y > x:
    print("y é maior do que x")
    
elif y < x:
    print("y é menor do que x")

elif y == x:
    print("y é igual a x")


print("código fora do bloco condicional")
print(y > x)
print(y < x)
print(y == x)"""

"""s = 'pernambuco'

for x in s:
    print(x)"""

"""for x in range(6):
    print(x)"""

"""for x in range(5,8):
    print(x)"""

"""for x in range(2,10,5):
    print(x)"""

#criar senhas

#maiusculas e minusculas
#simbolos e espacos

""" 
securitiy =  chave
53cur1ty = senha 

hex

1 = 1
2 = 2
3 = 3
até 9 = 9
10 = A
11 = B
12 = C
13 = D
14 = E
15 = F

"""

"""chave = input("digite a base da sua senha: ")
senha = ""
for letra in chave:
    if letra in "Aa": senha = senha + "10"
    elif letra in "Bb": senha = senha + "11"
    elif letra in "Cc": senha = senha + "12"
    elif letra in "Dd": senha = senha + "13"
    elif letra in "Ee": senha = senha + "14"
    elif letra in "Ff": senha = senha + "15"
    elif letra in "Rr": senha = senha + "#"
    elif letra in "Ss": senha = senha + "%"
    elif letra in "Mm": senha = senha + "$"
    else: senha = senha + letra
print(senha)"""

"""chave = input("digite a base da sua senha: ")
senha = ""
for letra in chave:
    if letra in "Aa": senha = senha + "1"
    elif letra in "Bb": senha = senha + "@"
    elif letra in "Cc": senha = senha + "2"
    elif letra in "Dd": senha = senha + "3"
    elif letra in "Ee": senha = senha + "4"
    elif letra in "Ff": senha = senha + "5"
    elif letra in "Rr": senha = senha + "#"
    elif letra in "Ss": senha = senha + "%"
    elif letra in "Mm": senha = senha + "$"
    else: senha = senha + letra
print(senha)"""

"""#trocando variaceis em python
x = input('insira o valor de x: ')
y = input('insira o valor de y: ')

#criaremos uma variavel temporaria

temp = x
x = y
y = temp

print(f'o valor de x depois da troca: {x}')
print(f'o valor de y depois da troca: {y}')"""

"""numero = int(input('digite um numero: '))

if numero > 0: print(f'o {numero} e positivo')
elif numero == 0: print(f'o {numero} e igual a zero')
else:
    print(f'o {numero} e negativo')"""

#codigo para adivinhar um numero
#do while


"""projeto mini game 1/2: codigo para adivinhar um numero"""

"""palpite = 0
numero = 9

while palpite != numero:
    print('qual o numero correto? ')
    palpite = int(input())

print('parabens voce acertou')
#print('voce errou')"""


"""projeto mini game 2/2: codigo para adivinhar um numero"""

"""palpite = 5
numero = 9

while bool(palpite) is True:
    print('qual o numero correto? ')
    palpite = int(input())
    if palpite == numero:
        print('parabens voce acertou')
else:
    print('voce errou')

print(bool(palpite))"""

"""palpite = 5
numero = 9

while bool(palpite) is True:
    print('qual o numero correto? ')
    palpite = int(input())
    if palpite == numero:
        print('parabens voce acertou')
        break
    else: print('voce errou')
else:
    print('erro na aplicacao2')

print(bool(palpite))"""

"""do while"""

"""palpite = 0
numero = 9

while True:
    print('qual o numero correto? ')
    palpite = int(input())
    if palpite == numero:
        print('parabens voce acertou')
        break
    else: print('voce errou')
else:
    print('erro na aplicacao')
    print(bool(palpite))"""

#numero par

"""como descobrir se um numero é impar ou par"""

#0,2,4,6,8,10,12,14...
#0/2,2/2,4/2,6/6... divisao inteira, resto 0

"""print(45 * '-')
numero = int(input('insira um numero para saber se o mesmo e par: '))
while (numero % 2) == 0:
    print(f'o {numero} e par')
    print(45 * '-')
else:
    print(f'o {numero} e impar')
print(45 * '-')"""

"""print(45 * '-')
while True:
    numero = int(input('insira um numero para saber se o mesmo e par: '))
    if (numero % 2) == 0:
        print(f'o {numero} e par')
        print(45 * '-')
    else: 
        print(f'o {numero} e impar')
        print(45 * '-')"""

#fatorial de um numero
# 4! = 4*3*2*1
# 9! = 9*8*7*6*5*4*3*2*1
# 0! = 1
# 1! = 1

"""numero = int(input("insira um numero: "))
fatorial = 1

if numero < 0:
    print('nao existe fatorial de numeros negativos')
elif numero == 0:
    print(f'o fatorial de {numero} e 1')
else:
    for x in range(1, numero+1):
        fatorial = fatorial*x
    print(f'o fatorial de {numero} e: {fatorial}')"""

"""numero = int(input("insira um numero: "))
fatorial = 1

if numero < 0:
    print('nao existe fatorial de numeros negativos')
elif numero == 0:
    print(f'o fatorial de {numero} e 1')
else:
    for x in range(1, numero+1):
        fatorial *= x
    print(f'o fatorial de {numero} e: {fatorial}')"""

#numeros primos

"""print(30 * '-')
numero = int(input("insira um numero para saber se e primo: "))

if numero > 1:
    for x in range(2, numero):
        if (numero % x) == 0:
            print('esse numero nao e primo.')
            break
    else:
        print('esse numero e primo.')
else:
    print('esse numero nao e primo. numero menor ou igual a 1')
print(30 * '-')"""

#continue e pass

