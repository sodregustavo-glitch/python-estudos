from termostato import *
from rich import print, inspect
from rich.traceback import install
install()

def main():
    t = Termostato()
    '''try:
        t.temperatura = 20.3
        print(t.ftemperatura)
    except Exception as e:
        print(f'Houve um problema: {e}')'''
    t.temperatura = 20.3
    print(t.ftemperatura)
    #inspect(t, private=True, methods=True)


if __name__ == '__main__':
    main()