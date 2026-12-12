from diáriosecreto import *
from rich import print, inspect


def main():
    d = DiárioSecreto()
    d.escrever('Eu sou o Gustavo.')
    d.escrever('Tenho 28 anos.')

    try:
        print(d.ler('CeV!@'))
    except Exception as e:
        print(f'[red]Erro: {e}[/]')

if __name__ == '__main__':
    main()