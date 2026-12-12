from rich import inspect
from classesEx005 import Aluno, Professor, Funcionário


def main():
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

if __name__ == '__main__':
    main()