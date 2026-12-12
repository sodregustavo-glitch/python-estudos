from rich import print
print('Olá, [red]Mundo[/]! :earth_americas:')
print('Olá, [bold green on white]Pequeno Gafanhoto[/]! :vulcan_salute:')
'python -m rich.emoji'


from rich import print
from rich.panel import Panel

caixa = Panel('[white]Esse aqui é um painel de exemplo.[/]:+1:', title='Exemplo', style='red', width=35)
print(caixa)


from rich import print
from rich.table import Table

tabela = Table(title='Tabela de Preços.')
tabela.add_column('Nome', justify='left', style='red')
tabela.add_column('Preço',justify='left', style='blue')
tabela.add_row("Lápis", 'R$1,50')
tabela.add_row('Borracha', 'R$2,00')

print(tabela)


from rich import print
from rich import inspect

class ContaBancária:
    '''
    Cria uma conta bancária e permite fazer saques e depósitos.
    '''
    def __init__(self, id, nome, saldo = 0):
        self.id = id
        self.titular = nome
        self.saldo = saldo
        print(f'Conta {self.id} criada com sucesso. Saldo atual de R${self.saldo:,.2f}')

    def __str__(self):
        return f'A conta bancária de código {self.id} está no nome de {self.titular} e possui saldo de R${self.saldo:,.2f}'

    def depósito(self, valor):
        self.saldo += valor
        print(f'Depósito de R${valor:,.2f} autorizado na conta {self.id}.')

    def saque(self, valor):
        if valor > self.saldo:
            print(f'O valor de R${valor:,.2f} não pode ser sacado, pois está acima do saldo da conta.')
        else:
            self.saldo -= valor
            print(f'Saque de R${valor:,.2f} autorizado na conta {self.id}.')


c = ContaBancária(111, 'José', 1000)
inspect(c)


from rich.traceback import install
install()


def divisao(x, y):
    return x / y


print(divisao(50, 0))