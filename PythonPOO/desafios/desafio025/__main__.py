from fretes_transportes import *
from rich import print, inspect


def main():
    dist = 8
    entrega = Drone(dist)
    #Também poderia ser assim, caso eu não fizesse o return com o nome das classes:
    #print(f"Frete de {type(entrega).__name__} para uma distância de {dist}km custará: R${entrega.calcular_frete()}")
    print(entrega.calcular_frete())


if __name__ == '__main__':
    main()