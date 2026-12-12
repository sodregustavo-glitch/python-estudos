from banco import *

def main():
    cc = ContaBancária(111, 'Gustavo', 10_000)
    #cc.saque(500)
    cc.nome = 'ferreira'
    print(cc)

if __name__ == '__main__':
    main()