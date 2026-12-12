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

#estruturas de repetição
"""while
for
do while*"""

"""a = 0
while a <= 5:
    print(a <= 5)
    print(a)
    a = a + 1
else:
    print(f'o valor de a não é menor ou igual a 5. valor de a: {a}')"""

""""
chave = input('digite a base da sua senha: ')
senha = ''
for letra in chave:
    if letra in 'Aa': senha = senha + '1'
    elif letra in 'Bb': senha = senha + '2'
    elif letra in 'Cc': senha = senha + '3'
    elif letra in 'Dd': senha = senha + '4'
    elif letra in 'Ee': senha = senha + '5'
    elif letra in 'Ff': senha = senha + '6'
    else: senha =  senha + letra
print(senha)
"""

