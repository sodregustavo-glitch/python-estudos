#desafios POO

#1.

'''from rich import print
from rich import inspect

class Funcionário:

    empresa = 'Curso em Vídeo'

    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentação(self) -> str:
        return f':people_holding_hands: Olá, sou [blue]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} na empresa {Funcionário.empresa}.'
    


c1 = Funcionário('Maria', 'Administração', 'Diretora')
print(c1.apresentação())
c2 = Funcionário('Pedro', 'TI', 'Programador')
print(c2.apresentação())'''

#2.

'''from rich import print
from rich.panel import Panel
from rich.traceback import install
install()


class Produto:

    def __init__(self, nome, preço):
        self.nome = nome
        self.preco = preço

    
    def etiqueta(self):
       conteudo = f'[white]{self.nome.center(30, ' ')}[/]'
       conteudo += f'{'-' * 30}'
       precof = f'R${self.preco:,.2f}'
       conteudo += f'[white]{precof.center(30, '.')}[/]'
       etiqueta = Panel(conteudo, title='Produto', style='red', width=34)
       return etiqueta
    

p1 = Produto('Iphone 17 Pro Max', 25_000.00)
print(p1.etiqueta())'''

#3.

"""from rich import print
from rich.panel import Panel
from rich.traceback import install
install()


class Churrasco:

    def __init__(self, título, quant):
        self.titulo = título
        self.quant = quant


    def analisar(self):
        return Panel(f'''Analisando [green]{self.titulo}[/] com [blue]{self.quant} convidados.[/]
Cada participante comerá 0.4Kg de carne e cada Kg custa R$82,40.
Recomendo comprar [blue]{self.conta_carne(self.quant):.1f}Kg[/] de carne.
O custo total será de [green]R${self.custo_total(self.quant):,.2f}.[/]
Cada pessoa pagará [yellow]R${self.custo_pessoa(self.quant):,.2f}[/] para participar.''', title=self.titulo, width=70)

    def custo_carne(self, quant):
        totcarne = quant * 0.4
        return totcarne
    
    def custo_total(self, quant):
        custo = quant * 0.4 * 82.4
        return custo
    
    def custo_pessoa(self, quant):
        custo_unitario = (quant * 0.4 * 82.4) / quant
        return custo_unitario


c1 = Churrasco('Curras dos Amigos', 15)
print(c1.analisar())"""

#4.

'''from rich import print
from time import sleep
from rich.traceback import install
install()

class Livro():

    def __init__(self, título, páginas):
        self.titulo = título
        self.paginas = páginas
        self.totpaginas = páginas
        self.pagina_atual = 1
        print(f':open_book: [blue]Você acabou de abrir o livro [red]"{self.titulo}"[/] que tem [green]{self.paginas} páginas[/] no total. Você agora está na [yellow]página {self.pagina_atual}.[/]')


    def avançar_paginas(self, qtd = 1):
        cont = 0
        for pg in range(0, qtd, 1):
            if not self.fim_do_livro():
                self.pagina_atual += 1
                print(f'Pág{self.pagina_atual} :arrow_forward: ', end='')
                cont += 1
                sleep(0.5)
        print(f'[blue]Você avançou {cont} páginas e agora está na [yellow]página {self.pagina_atual}.[/][/]')
        if self.fim_do_livro():
            print(f':green_book: [green]Você terminou o livro [red]{self.titulo}.[/]')

    
    def fim_do_livro(self) -> bool:
        return True if self.pagina_atual == self.totpaginas else False

    
l1 = Livro('10 coisas que aprendi', 20)
l1.avançar_paginas(10)
l1.avançar_paginas(10)'''

#5. 

'''from rich import print
from rich.panel import Panel
from rich import inspect
from rich.traceback import install
install()


class Gamer:
    
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.favoritos = []

    def add_favoritos(self, game):
        game = game.title()
        self.favoritos.append(game)
        self.favoritos.sort()

    def ficha(self):
        conteudo = f'Nome real: [black on red]{self.nome}[/]'
        conteudo += f'\nJogos Favoritos:'
        for game in self.favoritos:
            conteudo += f'\n:video_game: [red]{game}[/]'
        painel = Panel(conteudo, title=f'Jogador(a) <{self.nick}>', width=35)
        print(painel)


j1 = Gamer('Fabrício da Silva', 'detonator2025')
j1.add_favoritos('mario bros')
j1.add_favoritos('Sonic')
j1.add_favoritos('god of war')
j1.add_favoritos('Fortnite')
j1.ficha()

j2 = Gamer('Olívia Souza', 'peach_raivosa')
j2.add_favoritos('Shadow of the Colossus')
j2.add_favoritos('Call of dutty')
j2.add_favoritos('Need for speed underground 2')
j2.add_favoritos('alan wake 2')
j2.ficha()'''

#6.

'''from rich import print
from rich import inspect
from rich.traceback import install
install()


class Caneta:

    def __init__(self, cor = 'azul'):
        escolha = ''
        match cor.lower().strip():
            case 'azul':
                escolha = '[blue]'
            case 'vermelho' | 'vermelha':
                escolha = '[red]'
            case 'verde':
                escolha = '[green]'
            case _:
                escolha = '[white]'
        self.cor = escolha
        self.tampada = True

    def escrever(self, msg):
        if self.tampada:
            print(f':prohibited: A {self.cor}caneta[/] está tampada.')
        else:
            print(f'{self.cor}{msg}[/] ', end='')

    def quebrar_linha(self, qtd = 1):
        print('\n' * qtd, end='')

    def destampar(self):
        self.tampada = False

    def tampar(self):
        self.tampada = True


c1 = Caneta('azul')
c2 = Caneta('vermelha')
c3 = Caneta('verde')

c1.destampar()
c2.destampar()

c1.escrever('Olá, Mundo!')
c2.escrever('Funciona!')
c3.escrever('Deu Certo!')'''

#7.

'''from rich import print
from rich.panel import Panel
from rich.traceback import install
install()


class ControleRemoto:
    canal_min:int = 1
    canal_max:int = 5
    volume_min:int = 1
    volume_max:int = 6

    def __init__(self, canal = 1, volume = 3):
        self.canal_atual:int = canal
        self.volume_atual:int = volume
        self.ligado:bool = False

    def ligar_deligar(self):
        self.ligado = not self.ligado

    def canal_mais(self):
        if self.ligado:
            if self.canal_atual == ControleRemoto.canal_max:
                self.canal_atual = ControleRemoto.canal_min
            else:
                self.canal_atual += 1

    def canal_menos(self):
        if self.ligado:
            if self.canal_atual == ControleRemoto.canal_min:
                self.canal_atual = ControleRemoto.canal_max
            else:
                self.canal_atual -= 1

    def volume_mais(self):
        if self.ligado:
            if self.volume_atual != ControleRemoto.volume_max:
                self.volume_atual += 1

    def volume_menos(self):
        if self.ligado:
            if self.volume_atual != ControleRemoto.volume_min:
                self.volume_atual -= 1

    def mostrarTV(self):
        conteudo = ''
        if not self.ligado:
            conteudo = f':prohibited: [red]A TV está desligada.[/]'
        else:
            conteudo = f'CANAL  = '
            for c in range(ControleRemoto.canal_min, ControleRemoto.canal_max + 1):
                if c == self.canal_atual:
                    conteudo += f'[black on yellow] {c} [/]'
                else:
                    conteudo += f' {c} '

            conteudo += f'\nVOLUME = '
            for v in range(ControleRemoto.volume_min, ControleRemoto.volume_max + 1):
                if v <= self.volume_atual:
                    conteudo += f'[black on cyan] [/]'
                else:
                    conteudo += f'[black on white] [/]'

        tv = Panel(conteudo, title='[ TV ]', width=30)
        print(tv)


c = ControleRemoto()
while True:
    c.mostrarTV()
    comando = str(input(f'< CH{c.canal_atual} >   - VOL{c.volume_atual} +  '))
    match comando:
        case '0':
            break
        case '@':
            c.ligar_deligar()
        case '>':
            c.canal_mais()
        case '<':
            c.canal_menos()
        case '+':
            c.volume_mais()
        case '-':
            c.volume_menos()
    print('\n' * 20)'''

