from ex008 import *


def main():
    c1 = ContaBancária(111, 'Maria', 5_000)
    c1.depósito(500)
    c1.saque(100)
    #c1._ContaBancária__saldo = 0
    print(c1)

if __name__ == '__main__':
    main()