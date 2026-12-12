from hashlib import sha256
from abc import ABC, abstractmethod
from pwinput import pwinput
from datetime import date
from rich import print, inspect
from rich.table import Table
from rich.panel import Panel
from rich.traceback import install
install()

#Exercício 1 de herança

'''class Animal:
    def __init__(self, nome='', idade=0):
        self.nome = nome.strip().title()
        self.idade = idade

    def apresentar(self):
        return f'Olá!! Meu nome é {self.nome} e eu tenho {self.idade} anos!!'
    

class Cachorro(Animal):
    def __init__(self, nome='', idade=0):
        super().__init__(nome, idade)


class Gato(Animal):
    def __init__(self, nome='', idade=0):
        super().__init__(nome, idade)'''

#Exercício 2 de herança

'''class Veículo:
    def __init__(self, marca='', modelo=''):
        self.marca = marca.strip().title()
        self.modelo = modelo.strip().title()


class Carro(Veículo):
    def __init__(self, marca='', modelo='', portas=2):
        super().__init__(marca, modelo)
        self.portas = portas

    def apresentar(self):
        conteúdo = f'Marca: {self.marca}\nModelo: {self.modelo}\nPortas: {self.portas}'
        return Panel(conteúdo, title='Detalhes do Veículo', width=40, style='yellow')


class Moto(Veículo):
    def __init__(self, marca='', modelo='', cilindradas=50):
        super().__init__(marca, modelo)
        self.cilidrada = cilindradas

    def apresentar(self):
        conteúdo = f'Marca: {self.marca}\nModelo: {self.modelo}\nCilindradas: {self.cilidrada}cc'
        return Panel(conteúdo, title='Detalhes do Veículo', width=40, style='bright_blue')'''

#Exercício 3 de herança

'''class Pessoa:
    def __init__(self, nome='', cpf='000.000.000-00'):
        self.nome = nome.strip().title()
        self.cpf = cpf


class Aluno(Pessoa):
    def __init__(self, nome='', cpf='000.000.000-00', matricula=''):
        super().__init__(nome, cpf)
        self.matricula = matricula.strip().title()

    def apresentar(self):
        return f'O aluno {self.nome}, de cpf {self.cpf},  está matriculado no curso {self.matricula}.'
'''

#Exercício 4 de herança

'''class Funcionário:
    def __init__(self, nome='', salario=0):
        self.nome = nome.strip().title()
        self.salario = salario


class Gerente(Funcionário):
    def __init__(self, nome='', salario=0, setor=''):
        super().__init__(nome, salario)
        self.setor = setor

    def apresentar(self):
        conteudo = f'Nome: {self.nome}\nSetor: {self.setor}\nSalário: R${self.salario:,.2f}'
        return Panel(conteudo, title='Ficha do Funcionário', width=50, style='bright_red')'''

#Exercício 5 de herança

'''class Produto:
    def __init__(self, nome='', preco=0):
        self.nome = nome.strip().title()
        self.preco = preco


class ProdutoPerecível(Produto):
    def __init__(self, nome='', preco=0, ano=0, mes=0, dia=0):
        super().__init__(nome, preco)
        self.vencimento = date(ano, mes, dia)

    def data_validade(self):
        hoje = date.today()
        if hoje > self.vencimento:
            return f'O Produto {self.nome} está vencido. Data de vencimento: {self.vencimento}'
        else:
            return f'O Produto {self.nome} está dentro da validade. Data de vencimento: {self.vencimento}'
'''

#Exercício 6 de herança

'''class Conta:
    def __init__(self, numero=0, saldo=0):
        self.numero = numero
        self.saldo = saldo


class ContaCorrente(Conta):
    LIMITE = 3000
    def __init__(self, numero=0, saldo=0):
        super().__init__(numero, saldo)
        self.limite = ContaCorrente.LIMITE'''

#Exercício 7 de herança

'''class Mídia:
    def __init__(self, titulo=''):
        self.titulo = titulo.strip().title()


class Livro(Mídia):
    def __init__(self, titulo='', autor=''):
        super().__init__(titulo)
        self.autor = autor.strip().title()

    def apresentar(self):
        conteudo = f'Nome: {self.titulo}\nAutor: {self.autor}'
        return Panel(conteudo, title='Informações do Livro', width=50, style='bright_red')
    

class Filme(Mídia):
    def __init__(self, titulo='', diretor=''):
        super().__init__(titulo)
        self.diretor = diretor.strip().title()

    def apresentar(self):
        conteudo = f'Nome: {self.titulo}\nDiretor: {self.diretor}'
        return Panel(conteudo, title='Informações do Filme', width=50, style='bright_red')'''

#Exercício 8 de herança

'''class Dispositivo:
    def __init__(self, marca=''):
        self.marca = marca.strip().title()


class Notebook(Dispositivo):
    def __init__(self, marca='', modelo='', ano=0):
        super().__init__(marca)
        self.modelo = modelo.strip().title()
        self.ano = ano

    def apresentar(self):
        conteudo = f'Marca: {self.marca}\nModelo: {self.modelo}\nAno: {self.ano}'
        return Panel(conteudo, title='Informações do Filme', width=50, style='bright_blue')


class Smartphone(Dispositivo):
    def __init__(self, marca='', modelo='', ano=0):
        super().__init__(marca)
        self.modelo = modelo.strip().title()
        self.ano = ano

    def apresentar(self):
        conteudo = f'Marca: {self.marca}\nModelo: {self.modelo}\nAno: {self.ano}'
        return Panel(conteudo, title='Informações do Filme', width=50, style='bright_green')'''

#Exercício 9 de herança

'''class Ingresso:
    def __init__(self, valor=0):
        self.valor = valor


class IngressoVIP(Ingresso):
    def __init__(self, valor=0, taxa=12.0):
        super().__init__(valor)
        self.taxa = taxa

    def apresentar(self):
        conteudo = f'Ingresso VIP: {self.valor}\nTaxa: {self.taxa}\nValor Final: {self.valor + self.taxa}'
        return Panel(conteudo, title='Informações do Ingresso', width=50, style='indian_red')'''

#Exercício 10 de herança

'''class FormaPagamento:
    def __init__(self, valor=0):
        self.valor = valor


class Pix(FormaPagamento):
    def __init__(self, valor=0):
        super().__init__(valor)

    def pagamento(self):
        return f'O valor total do pix ficou em: R${self.valor:,.2f}'


class Cartão(FormaPagamento):
    def __init__(self, valor=0):
        super().__init__(valor)

    def pagamento(self):
        valor_parcela = 0
        while True:
            x = int(input('Forma de pagar: \n[1] Crédito\n[2] Débito\nOpção: '))
            if x == 1:
                y = int(input('Quantas parcelas? \n[1] 2x sem juros\n[2] 3x sem juros\nOpção: '))
                if y == 1:
                    valor_parcela = self.valor / (y+1)
                    return f'O valor das 2 parcelas ficou em: R${valor_parcela:,.2f}'
                elif y == 2:
                    valor_parcela = self.valor / (y+1)
                    return f'O valor das 3 parcelas ficou em: R${valor_parcela:,.2f}'
            else:
                return f'O valor total no débito ficou em: R${self.valor:,.2f}'
'''

#Exercício 1 de abstração

'''class Forma(ABC):

    def __init__(self, base=0, altura=0):
        self.base = base
        self.altura = altura

    @abstractmethod
    def area(self):
        pass


class Quadrado(Forma):
    def __init__(self, base=0, altura=0):
        super().__init__(base, altura)
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura
    

class Retângulo(Forma):
    def __init__(self, base=0, altura=0):
        super().__init__(base, altura)
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura'''

#Exercício 2 de abstração

'''class Animal(ABC):
    def __init__(self, nome=''):
        self.nome = nome

    @abstractmethod
    def emitir_som(self):
        pass


class Gato(Animal):
    def __init__(self, nome=''):
        super().__init__(nome)
        self.nome = nome

    def emitir_som(self):
        return f'{self.nome} diz: Miau! Miau!'
    

class Cachorro(Animal):
    def __init__(self, nome=''):
        super().__init__(nome)
        self.nome = nome

    def emitir_som(self):
        return f'{self.nome} diz: Au! Au!'
'''

#Exercício 3 de abstração

'''class Pagamento(ABC):
    def __init__(self, valor=0):
        self.valor = valor

    @abstractmethod
    def pagar(self):
        pass


class Pix(Pagamento):
    def __init__(self, valor=0):
        super().__init__(valor)
        self.valor = valor

    def pagar(self):
        return f'Pagamento do valor R${self.valor:,.2f} efetuado no Pix.'
    

class Boleto(Pagamento):
    def __init__(self, valor=0):
        super().__init__(valor)
        self.valor = valor

    def pagar(self):
        return f'Pagamento do valor R${self.valor:,.2f} efetuado no Boleto.'
'''

#Exercício 4 de abstração

'''class Documento(ABC):
    def __init__(self, nome=''):
        self.nome = nome

    @abstractmethod
    def resumir(self):
        pass


class Artigo(Documento):
    def __init__(self, nome='', paginas=0, autor=''):
        super().__init__(nome)
        self.nome = nome.strip().title()
        self.paginas = paginas
        self.autor = autor.strip().title()

    def resumir(self):
        return f'Resumo do artigo:\nNome: {self.nome}\nAutor: {self.autor}\nPáginas: {self.paginas}'
    

class Livro(Documento):
    def __init__(self, nome='', paginas=0, autor=''):
        super().__init__(nome)
        self.nome = nome.strip().title()
        self.paginas = paginas
        self.autor = autor.strip().title()

    def resumir(self):
        return f'Resumo do livro:\nNome: {self.nome}\nAutor: {self.autor}\nPáginas: {self.paginas}'
'''

#Exercício 5 de abstração

'''class Funcionário(ABC):

    sal_minimo = 1_612
    desc_inss = 7.5

    def __init__(self, nome = None):
        self.nome = nome
        self.sal_bruto = 0
        self.sal_liquido = 0

    @abstractmethod
    def calcular_salario(self):
        pass

    def analisar_salario(self):
        base = self.sal_liquido / Funcionário.sal_minimo
        mensagem = f'O salário de [blue]{self.nome}([purple]{self.__class__.__name__}[/])[/] é de [green]R${self.sal_liquido:,.2f}[/] e corresponde a [yellow]{base:.1f} salários mínimos[/].'
        return Panel(mensagem, title='Análise de Salário', width=60, style='orange_red1')


class FuncionárioHorista(Funcionário):

    def __init__(self, nome=None, valor_hora = 7.37, qtd_horas = 220):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trab = qtd_horas
        self.sal_bruto = self.valor_hora * self.horas_trab
    
    def calcular_salario(self):
        self.sal_liquido = self.sal_bruto - (self.sal_bruto * Funcionário.desc_inss / 100)


class FuncionárioMensalista(Funcionário):

    def __init__(self, nome=None, salario_bruto = Funcionário.sal_minimo):
        super().__init__(nome)
        self.sal_bruto = salario_bruto
    
    def calcular_salario(self):
        self.sal_liquido = self.sal_bruto - (self.sal_bruto * Funcionário.desc_inss / 100)'''

#Exercício 6 de abstração

'''class Mídia(ABC):
    def __init__(self, nome='', tipo=''):
        self.nome = nome.strip().title()
        self.tipo = tipo.strip().upper()

    @abstractmethod
    def reproduzir(self):
        pass


class Música(Mídia):
    def __init__(self, nome='', tipo='', duração_hora=0, duração_min=0, duração_seg=0):
        super().__init__(nome, tipo)
        self.duracaohora = duração_hora
        self.duracaominuto = duração_min
        self.duracaosegundo = duração_seg


    def reproduzir(self):
        conteudo = f'Nome do Disco: {self.nome}\nMídia: {self.tipo}\nDuração: {self.duracaohora}h {self.duracaominuto}min {self.duracaosegundo}s.'
        return Panel(conteudo, title='Reproduzindo Mídia', width=45, style='bright_red')
    

class Vídeo(Mídia):
    def __init__(self, nome='', tipo='', duração_hora=0, duração_min=0, duração_seg=0):
        super().__init__(nome, tipo)
        self.duracaohora = duração_hora
        self.duracaominuto = duração_min
        self.duracaosegundo = duração_seg

    def reproduzir(self):
        conteudo = f'Nome do DVD: {self.nome}\nMídia: {self.tipo}\nDuração: {self.duracaohora}h {self.duracaominuto}min {self.duracaosegundo}s.'
        return Panel(conteudo, title='Reproduzindo Mídia', width=45, style='bright_red')'''

#Exercício 7 de abstração

'''class Veículo(ABC):
    def __init__(self, marca='', modelo=''):
        self.marca = marca.strip().title()
        self.modelo = modelo.strip().title()

    @abstractmethod
    def mover(self):
        pass


class Carro(Veículo):
    def __init__(self, marca='', modelo=''):
        super().__init__(marca, modelo)

    def mover(self):
        return f'O carro {self.marca} {self.modelo} começou a se mover na estrada.'
    

class Barco(Veículo):
    def __init__(self, marca='', modelo=''):
        super().__init__(marca, modelo)

    def mover(self):
        return f'O barco {self.marca} {self.modelo} começou a se mover no mar.'
'''

#Exercício 8 de abstração

'''class Notificação(ABC):
    def __init__(self, rmt='', dst='', msg=''):
        self.rmt = rmt.strip().title()
        self.dst = dst.strip().title()
        self.msg = msg.strip().capitalize()

    @abstractmethod
    def enviar(self):
        pass


class Email(Notificação):
    def __init__(self, rmt='', dst='', msg=''):
        super().__init__(rmt, dst, msg)

    def enviar(self):
        conteudo = f'Remetente: {self.rmt}\nDestinatário: {self.dst}\nConteúdo: {self.msg}'
        return Panel(conteudo, title='Notificação de Email', width=45)
    

class SMS(Notificação):
    def __init__(self, rmt='', dst='', msg=''):
        super().__init__(rmt, dst, msg)

    def enviar(self):
        conteudo = f'Remetente: {self.rmt}\nDestinatário: {self.dst}\nConteúdo: {self.msg}'
        return Panel(conteudo, title='Notificação de SMS', width=45)'''

#Exercício 9 de abstração

'''class Conta(ABC):
    def __init__(self, nome='', saldo=0, id=0):
        self.nome = nome.strip().title()
        self.saldo = saldo
        self.id = id

    @abstractmethod
    def aplicar_taxa(self):
        pass


class ContaCorrente(Conta):
    def __init__(self, nome='', saldo=0, id=0, taxa=12):
        super().__init__(nome, saldo, id)
        self.taxa = taxa

    def aplicar_taxa(self):
        return f'A conta de número {self.id}, no nome de {self.nome}, com saldo de R${self.saldo:,.2f} terá a aplicação de uma taxa de R${self.taxa:,.2f} para manutenção.'
    

class ContaPremium(Conta):
    def __init__(self, nome='', saldo=0, id=0, taxa=25):
        super().__init__(nome, saldo, id)
        self.taxa = taxa

    def aplicar_taxa(self):
        return f'A conta de número {self.id}, no nome de {self.nome}, com saldo de R${self.saldo:,.2f} terá a aplicação de uma taxa de R${self.taxa:,.2f} para manutenção.'
'''

#Exercício 10 de abstração

'''class Dispositivo(ABC):
    def __init__(self, nome=''):
        self.nome = nome.strip().title()

    @abstractmethod
    def ligar(self):
        pass


class TV(Dispositivo):
    def __init__(self, nome=''):
        super().__init__(nome)
        self.ligada = False

    def ligar(self):
        if not self.ligada:
            self.ligada = True
            return f'A {self.nome} está ligada.'
        else:
            self.ligada = False
            return f'A {self.nome} está desligada.'
    

class ArCondicionado(Dispositivo):
    def __init__(self, nome=''):
        super().__init__(nome)
        self.ligado = False

    def ligar(self):
        if not self.ligado:
            self.ligado = True
            return f'O {self.nome} está ligado.'
        else:
            self.ligado = False
            return f'O {self.nome} está desligado.'
'''

#Exercício 1 de encapsulamento

'''class Pessoa:
    def __init__(self, nome='', idade=0, altura=0):
        self.nome = nome.strip().title()
        self.__idade = idade
        self.altura = altura

    def get_idade(self):
        return self.__idade
    
    def set_idade(self, valor):
        valor = abs(valor)
        if valor > 0 and valor < 100:
            self.__idade = valor
            return f'Idade Alterada!'
        else:
            return f'Idade Inválida!'
'''

#Exercício 2 de encapsulamento

'''class Conta:
    def __init__(self, nome='', id=0, saldo=0):
        self.nome = nome.strip().title()
        self.id = id
        self.__saldo = saldo

    def ver_saldo(self):
        return f'Saldo em conta: R${self.__saldo:,.2f}'
'''

#Exercício 3 de encapsulamento

'''class Termômetro:
    def __init__(self, temperatura=24):
        self.__temperatura = temperatura

    @property
    def temperatura(self):
        return f'Temperatura Atual: {self.__temperatura}{chr(176)}C'
    
    @temperatura.setter
    def temperatura(self, valor):
        valor = int(abs(valor))
        if valor <= 14:
            self.__temperatura = 14
        elif valor >= 30:
            self.__temperatura = 30
        else:
            self.__temperatura = valor'''

#Exercício 4 de encapsulamento

'''class Produto:
    def __init__(self, preco=0):
        self.__preco = preco

    @property
    def leitura(self):
        return f'O valor do produto é: R${self.__preco:,.2f}'
'''

#Exercício 5 de encapsulamento

'''class Aluno:
    def __init__(self, nota=0):
        self.__nota = nota

    @property
    def nota(self):
        return f'Nota do aluno: {self.__nota}'
    
    @nota.setter
    def nota(self, valor):
        valor = abs(valor)
        if 0 <= valor <= 10:
            self.__nota = valor
        else:
            raise ValueError(f'Nota Inválida!')'''

#Exercício 6 de encapsulamento

'''class Luz:
    def __init__(self):
        self.__ligada = False

    def ligar(self):
        if self.__ligada == False:
            self.__ligada = True
            return f'Luz ligada!'
        elif self.__ligada == True:
            return f'A luz já está ligada.'
        else:
            raise ValueError(f'Erro na aplicação!')
        
    def desligar(self):
        if self.__ligada == True:
            self.__ligada = False
            return f'Luz desligada!'
        elif self.__ligada == False:
            return f'A luz já está desligada.'
        else:
            raise ValueError(f'Erro na aplicação!')
        
    def estado(self):
        if self.__ligada == True:
            return f'A luz está ligada!'
        else:
            return f'A luz está desligada.'
'''

#Exercício 7 de encapsulamento

'''class Cronômetro:
    def __init__(self, segundos=0):
        self.__segundos = segundos

    def tic(self):
        self.__segundos += 1
        return f'{self.__segundos} segundo(s).'
'''

#Exercício 8 de encapsulamento

'''class Usuário:
    def __init__(self, senha=None):
        if senha is None:
            senha = self.pede_senha()
        self.__senha = sha256(senha.encode()).hexdigest()

    def pede_senha(self):
        while True:
            senha = str(pwinput('Senha: ')).strip()
            if len(senha) >= 6:
                break
        return senha
    
    def verificar_senha(self, chave=None):
        print(f'Verificando senha...')
        chave = self.pede_senha()
        chave = sha256(chave.encode()).hexdigest()
        if chave == self.__senha:
            return f'Senha válida!'
        else:
            raise ValueError(f'Senha Inválida!')'''

#Exercício 9 de encapsulamento

'''class Bateria:
    def __init__(self, nivel=70):
        self.__nivel = nivel
        print(f'Estado atual da bateria: {self.__nivel}%')

    def carregar(self):
        print('Carregando...')
        self.__nivel += 15
        if self.__nivel == 100 or self.__nivel >= 100:
            self.__nivel = 100
            return f'Bateria Carregada.'
        else:
            return f'Bateria carregou 15%. Estado atual: {self.__nivel}%'

    def descarregar(self):
        print('Descarregando...')
        self.__nivel -= 15
        if self.__nivel == 0 or self.__nivel <= 0:
            self.__nivel = 0
            return f'Bateria Descarregada.'
        else:
            return f'Bateria descarregou 15%. Estado atual: {self.__nivel}%'
'''

#Exercício 10 de encapsulamento

'''class Estoque:
    def __init__(self, quantidade=35, senha=None):
        self.__quantidade = quantidade
        if senha is None:
            senha = self.pede_senha()
        self.__hash = sha256(senha.encode()).hexdigest()

    def pede_senha(self):
        while True:
            senha = str(pwinput('Senha: ')).strip()
            if len(senha) >= 6:
                break
        return senha

    def entrada(self, qtd, chave=None):
        print(f'Validação...')
        if chave is None:
            chave = self.pede_senha()
            chave = sha256(chave.encode()).hexdigest()
            if chave == self.__hash:
                self.__quantidade += qtd
                return f'{qtd} unidade(s) adicionadas ao estoque.'
        else:
            raise ValueError(f'Senha Inválida! Operação Interrompida!')

    def saída(self, qtd, chave=None):
        print(f'Validação...')
        if chave is None:
            chave = self.pede_senha()
            chave = sha256(chave.encode()).hexdigest()
            if chave == self.__hash:
                self.__quantidade -= qtd
                return f'{qtd} unidade(s) retiradas do estoque.'
        else:
            raise ValueError(f'Senha Inválida! Operação Interrompida!')
        
    def qtd_estoque(self, chave=None):
        print(f'Validação...')
        if chave is None:
            chave = self.pede_senha()
            chave = sha256(chave.encode()).hexdigest()
            if chave == self.__hash:
                return f'Estoque: {self.__quantidade} unidade(s).'
        else:
            raise ValueError(f'Senha Inválida! Operação Interrompida!')'''

#Exerccício 11 de herança

'''class Funcionário:
    def __init__(self, nome='', setor='', salario=0):
        self.nome = nome.strip().title()
        self.setor = setor.strip().title()
        self.salario = salario
    
    def calcular_bonus(self):
        pass

class Analista(Funcionário):
    def __init__(self, nome='', setor='', salario=0, bonus=0.05):
        super().__init__(nome, setor, salario)
        self.bonus = bonus

    def calcular_bonus(self):
        sal_liquido = self.salario + (self.salario * self.bonus)
        conteudo = f'Salário: R${self.salario:,.2f}\nBônus: {self.bonus * 100}%\nSalário Final: R${sal_liquido:,.2f}'
        return Panel(conteudo, title='Folha Salarial', style='bright_red', width=45)

class Supervisor(Funcionário):
    def __init__(self, nome='', setor='', salario=0, bonus=0.075):
        super().__init__(nome, setor, salario)
        self.bonus = bonus

    def calcular_bonus(self):
        sal_liquido = self.salario + (self.salario * self.bonus)
        conteudo = f'Salário: R${self.salario:,.2f}\nBônus: {self.bonus * 100}%\nSalário Final: R${sal_liquido:,.2f}'
        return Panel(conteudo, title='Folha Salarial', style='bright_red', width=45)

class Diretor(Funcionário):
    def __init__(self, nome='', setor='', salario=0, bonus=0.1):
        super().__init__(nome, setor, salario)
        self.bonus = bonus

    def calcular_bonus(self):
        sal_liquido = self.salario + (self.salario * self.bonus)
        conteudo = f'Salário: R${self.salario:,.2f}\nBônus: {self.bonus * 100}%\nSalário Final: R${sal_liquido:,.2f}'
        return Panel(conteudo, title='Folha Salarial', style='bright_red', width=45)'''

#Exercício 12 de herança

'''class Pessoa:
    def __init__(self, nome='', cpf='', nascimento=''):
        self.nome = nome.strip().title()
        self.cpf = cpf.strip()
        self.nascimento = nascimento.strip()

    def dados_basicos(self):
        pass
    

class Professor(Pessoa):
    def __init__(self, nome='', cpf='', nascimento='', especialidade=''):
        super().__init__(nome, cpf, nascimento)
        self.especialidade = especialidade.strip().title()

    def dados_basicos(self):
        data_nasc = date.strptime(self.nascimento, '%d-%m-%Y')
        hoje = date.today()
        idade = hoje.year - data_nasc.year - ((hoje.month, hoje.day) < (data_nasc.month, data_nasc.day))
        conteudo = f'Nome: {self.nome}\nCPF: {self.cpf}\nIdade: {idade} anos\nEspecialidade: {self.especialidade}'
        return Panel(conteudo, title='Perfil Pessoal', width=40)
    
    def trabalhar(self):
        return f'{self.nome} vai comecar sua rotina de trabalho diária na área de {self.especialidade}.'
    

class Aluno(Pessoa):
    def __init__(self, nome='', cpf='', nascimento='', curso=''):
        super().__init__(nome, cpf, nascimento)
        self.curso = curso.strip().title()

    def dados_basicos(self):
        data_nasc = date.strptime(self.nascimento, '%d-%m-%Y')
        hoje = date.today()
        idade = hoje.year - data_nasc.year - ((hoje.month, hoje.day) < (data_nasc.month, data_nasc.day))
        conteudo = f'Nome: {self.nome}\nCPF: {self.cpf}\nIdade: {idade} anos\nCurso: {self.curso}'
        return Panel(conteudo, title='Perfil Pessoal', width=40)
    
    def estudar(self):
        return f'{self.nome} vai comecar sua rotina de estudo diário no curso de {self.curso}.'
'''

#Exercício 13 de herança

'''class ContaBancária:
    def __init__(self, titular='', id=0, saldo=0):
        self.titular = titular.strip().title()
        self.id = id
        self.saldo = saldo

    def depositar(self, valor):
        valor = abs(valor)
        if valor > 0:
            self.saldo += valor
    
    def sacar(self, valor):
        valor = abs(valor)
        if valor > 0:
            self.saldo -= valor


class ContaPoupança(ContaBancária):
    def __init__(self, titular='', id=0, saldo=0, taxa_rend=0.01):
        super().__init__(titular, id, saldo)
        self.taxa_rend = taxa_rend

    def rendimento(self):
        lucro = self.saldo * self.taxa_rend
        self.saldo += lucro
        return f'Seu dinheiro rendeu R${lucro:,.2f}'
    

class ContaCorrente(ContaBancária):
    def __init__(self, titular='', id=0, saldo=0, taxa_saque=7.5):
        super().__init__(titular, id, saldo)
        self.taxa_saque = taxa_saque

    def depositar(self, valor):
        return super().depositar(valor)
    
    def sacar(self, valor):
        valor = abs(valor)
        valor_final = valor + self.taxa_saque
        if valor_final <= self.saldo:
            self.saldo -= valor_final
            return f'Saque de R${valor:,.2f} realizado com taxa de R${self.taxa_saque:,.2f}'
        else:
            return f'Saldo Insuficiente!'
'''

#Exercício 14 de herança

'''class Veículo:
    def __init__(self, marca='', modelo='', vel_atual=0):
        self.marca = marca.strip().title()
        self.modelo = modelo.strip().title()
        self.velocidade = vel_atual

    def acelerar(self, valor):
        valor = abs(valor)
        if valor > 0:
            if self.velocidade >= 0:
                self.velocidade += valor
                return f'{self.marca} {self.modelo} está a {self.velocidade}km/h.'
        else:
            return f'O carro está parado.'

    def frear(self, valor):
        valor = abs(valor)
        if valor > 0:
            if self.velocidade > 0:
                self.velocidade -= valor
                return f'{self.marca} {self.modelo} está a {self.velocidade}km/h.'
        else:
            return f'O carro está parado.'


class CarroElétrico(Veículo):
    def __init__(self, marca='', modelo='', vel_atual=0, bateria=70):
        super().__init__(marca, modelo, vel_atual)
        self.bateria = bateria

    def nível_bateria(self):
        return f'O nível da bateria é de: {self.bateria}%'

    def acelerar(self, valor):
        return super().acelerar(valor)
    
    def frear(self, valor):
        return super().frear(valor)'''

#Exercício 15 de herança

'''class Usuário:
    def __init__(self, nome='', email=''):
        self.nome = nome.strip().title()
        self.email = email.strip().lower()

    def dados_usuário(self):
        return f'Nome: {self.nome}\nEmail: {self.email}'
    

class Adminiastrador(Usuário):
    def __init__(self, nome='', email=''):
        super().__init__(nome, email)
        self.admin = True
    
    def remover_usuários(self):
        if self.admin == True:
            return f'Você tem permissão para remover usuários.'
        else:
            raise TypeError(f'Você não tem permissão para remover usuários.')'''

#Exercício 16 de herança

'''class Documento:
    def __init__(self, titulo='', conteudo=''):
        self.titulo = titulo
        self.conteudo = conteudo

    
class Relatório(Documento):
    def __init__(self, titulo='', conteudo='', autor=''):
        super().__init__(titulo, conteudo)
        self.autor = autor

    def resumo(self):
        return f'Título: {self.titulo} | Conteúdo: {self.conteudo}\nAutor: {self.autor}'


class Contrato(Documento):
    def __init__(self, titulo='', conteudo='', partes_envolvidas=''):
        super().__init__(titulo, conteudo)
        self.partes = partes_envolvidas

    def resumo(self):
        return f'Título: {self.titulo} | Conteúdo: {self.conteudo}\nPartes Envolvidas: {self.partes}'
'''

#Exercício 17 de herança

'''class Animal:
    def __init__(self, nome=''):
        self.nome = nome

    def emitir_som(self):
        pass


class Gato(Animal):
    def __init__(self, nome=''):
        super().__init__(nome)

    def emitir_som(self):
        return f'{self.nome} diz: Miau! Miau!'
    

class Cachorro(Animal):
    def __init__(self, nome=''):
        super().__init__(nome)

    def emitir_som(self):
        return f'{self.nome} diz: Au! Au!'
'''

#Exercício 18 de heraença

