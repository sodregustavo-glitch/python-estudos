from abc import ABC, abstractmethod


class Pessoa(ABC):
    def __init__(self, nome = '', idade = 0):
        self.nome = nome
        self.idade = idade

    def fazer_aniversário(self):
        self.idade += 1

    @abstractmethod
    def estudar(self):
        pass


class Aluno(Pessoa):
    def __init__(self, nome='', idade=0, curso='', turma=''):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma

    def fazer_matricula(self):
        return f'{self.nome} acabou de fazer matrícula.'
    
    def estudar(self):
        return f'{self.nome} está estudando {self.curso} na turma {self.turma}.'


class Professor(Pessoa):
    def __init__(self, nome='', idade=0, especialidade='', nivel=''):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        return f'Prof. {self.nome} começou a dar aula.'
    
    def estudar(self):
        return f'Prof. {self.nome} é especialista em {self.especialidade} a nível {self.nivel}.'


class Funcionário(Pessoa):
    def __init__(self, nome='', idade=0, cargo='', setor=''):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        return f'{self.nome} acabou de bater ponto.'
    
    def estudar(self):
        return f'{self.nome} se especializa para a área de {self.setor}.'