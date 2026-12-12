from rich import inspect


class Pessoa:
    def __init__(self, nome = '', idade = 0):
        self.nome = nome
        self.idade = idade

    def fazer_aniversário(self):
        self.idade += 1


class Aluno(Pessoa):
    def __init__(self, nome='', idade=0, curso='', turma=''):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma

    def fazer_matricula(self):
        return f'{self.nome} acabou de fazer matrícula.'


class Professor(Pessoa):
    def __init__(self, nome='', idade=0, especialidade='', nivel=''):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        return f'{self.nome} começou a dar aula.'


class Funcionário(Pessoa):
    def __init__(self, nome='', idade=0, cargo='', setor=''):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        return f'{self.nome} acabou de bater ponto.'



a1 = Aluno('José', 17, 'Informática', 'T01')
a1.fazer_aniversário()
print(a1.fazer_matricula())
inspect(a1, methods=True)

p1 = Professor('Samuel', 37, 'Biologia', 'Mestre')
p1.fazer_aniversário()
print(p1.dar_aula())
inspect(p1, methods=True)

f1 = Funcionário('Cláudia', 27, 'Secretária', 'Secretaria')
f1.fazer_aniversário()
print(f1.bater_ponto())
inspect(f1, methods=True)