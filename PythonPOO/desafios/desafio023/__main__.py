from rich import print, inspect
from poliognos import *


def main():
    q = Quadrado(20)
    print(f'Um quadrado de lado {q.lado} tem perímetro de {q.perimetro():.1f}.')
    print(f'Um quadrado de lado {q.lado} tem área de {q.area():.1f}.')

    c = Circulo(12)
    print(f'Um círculo de raio {c.raio} tem perímetro de {c.perimetro():.1f}.')
    print(f'Um círculo de raio {c.raio} tem área de {c.area():.1f}.')

if __name__ == '__main__':
    main()