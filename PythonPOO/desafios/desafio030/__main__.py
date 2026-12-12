from criptografia import *

def main():

    c = Credencial()
    c.senha = 'CeV!@'
    print(c.senha)

    c.validar('ABC123')

if __name__ == '__main__':
    main()