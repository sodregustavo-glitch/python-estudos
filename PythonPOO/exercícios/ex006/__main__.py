from rich import print, inspect
from Aluno import Aluno
from Professor import Professor
from Funcionário import Funcionário


def main():
    a1 = Aluno('José', 17, 'Informática', 'T01')
    a1.fazer_aniversário()
    print(a1.fazer_matricula())

    p1 = Professor('Samuel', 37, 'Biologia', 'Mestre')
    p1.fazer_aniversário()
    print(p1.dar_aula())

    f1 = Funcionário('Cláudia', 27, 'Secretária', 'Secretaria')
    f1.fazer_aniversário()
    print(f1.bater_ponto())


if __name__ == '__main__':
    main()