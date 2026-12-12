from cafeteria import *
from rich import print, inspect

def main():
    b1 = Café()
    b2 = Chá()
    b3 = Leite()

    b1.preparar()
    b2.preparar()
    b3.preparar()

if __name__ == '__main__':
    main()