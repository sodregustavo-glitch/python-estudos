from Pessoa import Pessoa


class Funcionário(Pessoa):
    def __init__(self, nome='', idade=0, cargo='', setor=''):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        return f'{self.nome} acabou de bater ponto.'