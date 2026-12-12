class ContaBancária:
    '''
    Cria uma conta bancária e permite fazer saques e depósitos.
    '''
    def __init__(self, id, nome, saldo = 0):
        self.id = id
        self._titular = nome
        self.__saldo = saldo
        print(f'Conta {self.id} criada com sucesso. Saldo atual de R${self.__saldo:,.2f}')

    def __str__(self):
        #return f'A conta bancária de código {self.id} está no nome de {self._titular} e possui saldo de R${self.saldo:,.2f}'
        return f'Estado atual da conta: {self.__dict__}'

    def depósito(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f'Depósito de R${valor:,.2f} autorizado na conta {self.id}.')

    def saque(self, valor):
        valor= abs(valor)
        if valor > self.__saldo:
            print(f'O valor de R${valor:,.2f} não pode ser sacado, pois está acima do saldo da conta.')
        else:
            self.__saldo -= valor
            print(f'Saque de R${valor:,.2f} autorizado na conta {self.id}.')

'''c1 = ContaBancária(112, 'Gustavo', 3000)
print(c1)
c1.depósito(500)
print(c1)
c1.saque(4_000)
print(c1)
c1.saque(1500)
print(c1)'''