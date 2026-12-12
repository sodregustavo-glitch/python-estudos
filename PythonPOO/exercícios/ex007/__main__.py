from rich import inspect
from classes import Pessoa, Aluno, Professor, Funcionário


def main():
    a1 = Aluno('José', 17, 'Informática', 'T01')
    a1.fazer_aniversário()
    print(a1.fazer_matricula())
    print(a1.estudar())

    p1 = Professor('Samuel', 37, 'Biologia', 'Mestre')
    p1.fazer_aniversário()
    print(p1.dar_aula())
    print(p1.estudar())

    f1 = Funcionário('Cláudia', 27, 'Secretária', 'Secretaria')
    f1.fazer_aniversário()
    print(f1.bater_ponto())
    print(f1.estudar())
    

if __name__ == '__main__':
    main()