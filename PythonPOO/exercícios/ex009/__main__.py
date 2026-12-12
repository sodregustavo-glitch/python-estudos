from ex009 import *
from rich import print, inspect

def main():
    av1 = Avaliação('Pedro', 'Matemática', 9.5)
    print(av1.set_nota(5))
    inspect(av1, private=True)

if __name__ == '__main__':
    main()