from hashlib import sha256

class ContaBancária:
    '''
    Cria uma conta bancária e permite fazer saques e depósitos.
    '''
    def __init__(self, id:int, nome:str=None, saldo:float=0, chave:str=None):
        self._id = id
        self._titular = nome
        self.__saldo = saldo
        if chave is None:
            chave = self.pede_senha()
        self.__hash = sha256(chave.encode()).hexdigest()
        print(f'Conta {self._id} criada com sucesso. Saldo atual de R${self.__saldo:,.2f}')

    def pede_senha(self):
        from pwinput import pwinput
        while True:
            senha = str(pwinput('Senha: ')).strip()
            if len(senha) >= 6:
                break
        return senha
    
    def validar_senha(self, chave):
        usuario = sha256(chave.encode()).hexdigest()
        if usuario == self.__hash:
            return True
        else:
            return False
        
    def __str__(self):
        return f'A conta bancária de código {self._id} está no nome de {self._titular} e possui saldo de R${self.__saldo:,.2f}'
        #return f'Estado atual da conta: {self.__dict__}'

    def depósito(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f'Depósito de R${valor:,.2f} autorizado na conta {self._id}.')

    def saque(self, valor, chave=None):
        valor= abs(valor)

        if chave is None:
            chave = self.pede_senha()

        if self.validar_senha(chave):
            if valor > self.__saldo:
                print(f'O valor de R${valor:,.2f} não pode ser sacado, pois está acima do saldo da conta.')
            else:
                self.__saldo -= valor
                print(f'Saque de R${valor:,.2f} autorizado na conta {self._id}.')
        else:
            print(f'Senha Inválida! Saque não autorizado!')

    @property
    def nome(self):
        return self._titular
    
    @nome.setter
    def nome(self, novonome=None):
        chave = self.pede_senha()

        if self.validar_senha(chave):
            if len(novonome) >= 5:
                self._titular = novonome
        else:
            print('Senha Inválida! Nome não alterado!')