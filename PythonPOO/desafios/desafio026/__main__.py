from classesSalários import *
from rich import print, inspect


def main():
    f1 = FuncionárioHorista('José da Silva', 25, 250)
    f1.calcular_salario()
    print(f1.analisar_salario())

    f2 = FuncionárioMensalista('Maria de Souza', 8_500)
    f2.calcular_salario()
    print(f2.analisar_salario())

if __name__ == '__main__':
    main()