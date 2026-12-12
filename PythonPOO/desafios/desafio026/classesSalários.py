from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel


class Funcionário(ABC):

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
        self.sal_liquido = self.sal_bruto - (self.sal_bruto * Funcionário.desc_inss / 100)