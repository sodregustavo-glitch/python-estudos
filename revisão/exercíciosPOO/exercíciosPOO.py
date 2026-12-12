# Os 10 exercícios fáceis abaixo servem para consolidar a sintaxe e a lógica elementar de modelagem. O objetivo aqui é fazer você se sentir confortável com criação de classes, atributos e métodos simples, sem elevar demais a complexidade algorítmica.

#1. Crie uma classe Pessoa com os atributos nome e idade. Adicione um método apresentar() que retorne uma frase com esses dados.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Pessoa:

    def __init__(self, nome = '', idade = 0):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        return f'Olá, você é [red]{self.nome}[/] e tem [red]{self.idade} anos[/].'
    

p1 = Pessoa('Gustavo', 28)
print(p1.apresentar())'''

#2. Crie uma classe Livro com titulo, autor e paginas. Adicione um método resumo() que mostre as informações principais do livro.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Livro:

    def __init__(self, título = '', autor = '', páginas = 0):
        self.titulo = título
        self.autor = autor
        self.paginas = páginas

    def resumo(self):
        return Panel(f'O livro [white on red]{self.titulo}[/], do autor [blue]{self.autor}[/], contém [yellow]{self.paginas} páginas[/].', title='Principais Informações', width=55, style='green')
    

l1 = Livro('Vencer na Vida', 'Gustavo Sodré', 120)
print(l1.resumo())'''

#3. Crie uma classe Lampada com um atributo ligada iniciado como False. Adicione os métodos ligar(), desligar() e estado().

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Lâmpada:

    def __init__(self):
        self.ligado:bool = False

    def ligar(self):
        if self.ligado == True:
            pass
        else:
            self.ligado = not self.ligado

    def desligar(self):
        if self.ligado == False:
            pass
        else:
            self.ligado = not self.ligado

    def estado(self):
        if self.ligado == False:
            return Panel('A lâmpada está desligada.', title=':bulb:', width=40)
        else:
            return Panel('A lâmpada está ligada.', title=':light_bulb:', width=40)
        
l1 = Lâmpada()
l1.ligar()
print(l1.estado())
l1.ligar()
print(l1.estado())
l1.desligar()
print(l1.estado())
l1.desligar()
print(l1.estado())'''

#4. Crie uma classe ContaSimples com titular e saldo. Adicione os métodos depositar(valor) e ver_saldo().

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class ContaSimples:

    def __init__(self, id, titular, saldo):
        self.id = id
        self.titular = titular
        self.saldo = saldo
        print(f'Conta {self.id} criada com sucesso! Titular: [blue]{self.titular}. Saldo: [yellow]R${self.saldo:,.2f}[/]')

    def sacar(self, valor):
        if valor > self.saldo:
            return f'[red]Saque de R${valor:,.2f} NEGADO![/] Valor informado excede saldo da conta.'
        else:
            self.saldo -= valor
            return f'[green]Saque de R${valor:,.2f} APROVADO![/] Valor de [red]R${valor:,.2f}[/] sacado da conta [purple]{self.id}[/].'

    def depositar(self, valor):
        self.saldo += valor
        return f'Valor de [green]R${valor:,.2f}[/] depositado na conta [purple]{self.id}[/].'

    def ver_saldo(self):
        return Panel(f"""ID da conta: [purple]{self.id}[/]
Titular da conta: [blue]{self.titular}[/]
Saldo da conta: [yellow]R${self.saldo:,.2f}[/]""", title='Dados Bancários', width=40)
    
c1 = ContaSimples(14, 'Gustavo Sodré', 3_000)
print(c1.ver_saldo())
print(c1.depositar(1000))
print(c1.ver_saldo())
print(c1.sacar(5000))
print(c1.sacar(1500))
print(c1.ver_saldo())'''

#5. Crie uma classe Aluno com nome e nota. Adicione um método aprovado() que retorne True se a nota for maior ou igual a 7 e False caso contrário.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Aluno:

    def __init__(self, nome, nota):
        self.nome = nome
        self.nota = nota

    def aprovado(self):
        if self.nota >= 7.0:
            return True
        else:
            return False
        
a1 = Aluno('Gustavo', 8.7)
a2 = Aluno('Ferreira', 6.6)
print(a1.aprovado())
print(a2.aprovado())'''

#6. Crie uma classe Retangulo com largura e altura. Adicione métodos area() e perimetro().

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Retângulo:

    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
        print(f'O retângulo de base {self.base} e altura {self.altura} foi criado.')

    def área(self):
        área = self.base * self.altura
        return f'A área do retângulo é o resultado de multiplicação da base pela altura. Logo: [yellow]{self.base} x {self.altura} = {área}[/]'
    
    def perímetro(self):
        perímetro = (self.base + self.altura) * 2
        return f'O perímetro do retângulo é calculado pela soma de todos os lados. Logo: [red]{self.altura} + {self.altura} + {self.base} + {self.base} = {perímetro}[/]'
    
r1 = Retângulo(3, 5)
print(r1.área())
print(r1.perímetro())'''

#7. Crie uma classe Carro com marca, modelo e velocidade. Adicione os métodos acelerar() e frear(), alterando a velocidade em 10 unidades por chamada.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Carro:

    def __init__(self, marca, modelo, velocidade):
        self.marca = marca
        self.modelo = modelo
        self.velocidade_atual = velocidade
        print(f'O [green]{self.marca} {self.modelo}[/] está a uma velocidade de [red]{self.velocidade_atual}km/h[/].')

    def acelerar(self):
        self.velocidade_atual += 10
        return f'O [green]{self.marca} {self.modelo}[/] aumentou a velocidade e agora está a [red]{self.velocidade_atual}km/h[/].'

    def frear(self):
        self.velocidade_atual -= 10
        if self.velocidade_atual < 0:
            self.velocidade_atual = 0
            return f'O [green]{self.marca} {self.modelo}[/] está parado.'
        else:
            return f'O [green]{self.marca} {self.modelo}[/] baixou a velocidade e agora está a [red]{self.velocidade_atual}km/h[/].'
        
c1 = Carro('Lamborghini', 'Gallardo', 200)
print(c1.acelerar())
print(c1.frear())'''

#8. Crie uma classe Produto com nome e preco. Adicione um método aplicar_desconto(percentual) que altere o preço do objeto.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Produto:

    def __init__(self, nome, preço):
        self.nome = nome
        self.preço = preço
        print(Panel(f"""Produto: {self.nome}
Preço: R${self.preço:,.2f}""", title='Etiqueta', width=50))
        
    def aplicar_desconto(self, percentual):
        self.preço -= (self.preço * (percentual / 100))
        return Panel(f"""Produto: {self.nome}
Novo Preço: R${self.preço:,.2f}
Desconto Aplicado: {percentual:.1f}%""", title='Etiqueta', width=50)
    
p1 = Produto('Lenovo IdeaPad', 3000)
print(p1.aplicar_desconto(10))'''

#9. Crie uma classe Musica com titulo, artista e duracao. Adicione um método detalhes() que retorne uma descrição formatada.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Música:

    def __init__(self, título, artista, duração):
        self.nome = título
        self.autor = artista
        self.tempo = duração

    def detalhes(self):
        return Panel(f"""[red]Nome da música: {self.nome}[/]
[green]Artista: {self.autor}[/]
[blue]Duração: {self.tempo} min.[/]""", title='Detalhes', width=50, style='yellow')
    
m1 = Música('Faint', 'Linkin Park', 2.42)
print(m1.detalhes())'''

#10. Crie uma classe Interruptor com estado interno ligado/desligado. Adicione um método alternar() que troque automaticamente de um estado para o outro.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Interruptor:

    def __init__(self):
        self.estado = False
        print(f'O interruptor está desligado neste momento.')

    def alternar(self):
        if self.estado == False:
            self.estado = not self.estado
            return f'O interruptor agora está ligado.'
        else:
            self.estado = not self.estado
            return f'O interruptor agora está desligado.'
        
i1 = Interruptor()
print(i1.alternar())
print(i1.alternar())'''

#Exercícios medianos
#Os 15 exercícios medianos introduzem manutenção de estado com mais cuidado, pequenas regras de negócio e colaboração simples entre objetos. Aqui você começa a realmente “pensar em objetos” em vez de apenas “escrever classes”.

#11. Crie uma classe ContaBancaria com titular e saldo. Implemente depositar(valor), sacar(valor) e transferir(valor, outra_conta), impedindo saque acima do saldo.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class ContaBancária:

    def __init__(self, id, titular, saldo):
        self.id = id
        self.titular = titular
        self.saldo = saldo
        print(f'Conta {self.id} criada com sucesso! Titular: [blue]{self.titular}[/]. Saldo: [yellow]R${self.saldo:,.2f}[/]')

    def sacar(self, valor):
        if valor > self.saldo:
            return f'[red]Saque de R${valor:,.2f} NEGADO![/] Valor informado excede saldo da conta.'
        else:
            self.saldo -= valor
            return f'[green]Saque de R${valor:,.2f} APROVADO![/] Valor de [red]R${valor:,.2f}[/] sacado da conta [purple]{self.id}[/].'

    def depositar(self, valor):
        self.saldo += valor
        return f'Valor de [green]R${valor:,.2f}[/] depositado na conta [purple]{self.id}[/].'

    def ver_saldo(self):
        return Panel(f"""ID da conta: [purple]{self.id}[/]
Titular da conta: [blue]{self.titular}[/]
Saldo da conta: [yellow]R${self.saldo:,.2f}[/]""", title='Dados Bancários', width=40)
    
    def transferir(self, valor, outra_conta):
        if valor > self.saldo or valor <= 0:
            return f'[red]Tranferência de R${valor:,.2f} NEGADO![/] Valor informado excede saldo da conta.'
        else:
            self.saldo -= valor
            outra_conta.saldo += valor
            return f'Valor de [green]R${valor:,.2f}[/] transferido da conta [purple]{self.id}[/] para a conta [purple]{outra_conta.id}[/].'

c1 = ContaBancária(14, 'Gustavo', 3000)
c2 = ContaBancária(15, 'Ferreira', 1400)
print(c1.transferir(500, c2))
print(c1.ver_saldo())
print(c2.ver_saldo())'''


#12. Crie uma classe Termometro com atributo temperatura. Adicione métodos para aumentar e diminuir a temperatura, além de um método que informe se está “frio”, “agradável” ou “quente”.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Termômetro:

    def __init__(self, temperatura):
        self.temperatura:float = temperatura

    def aumentar_temp(self):
        self.temperatura += 1
        return f'A temperatura aumentou em [purple]1°C[/]. Agora está em [yellow]{self.temperatura:,.1f}°C[/].'
    
    def diminuir_temp(self):
        self.temperatura -= 1
        return f'A temperatura diminuiu em [purple]1°C[/]. Agora está em [yellow]{self.temperatura:,.1f}°C[/].'
    
    def estado(self):
        if self.temperatura < 25:
            return f'A temperatura está fria em [blue]{self.temperatura:,.1f}°C[/].'
        elif 25 <= self.temperatura <= 29:
            return f'A temperatura está agradável em [green]{self.temperatura:,.1f}°C[/].'
        else:
            return f'A temperatura está quente em [red]{self.temperatura:,.1f}°C[/].'
        
t1 = Termômetro(26)
print(t1.estado())
print(t1.aumentar_temp())
print(t1.aumentar_temp())
print(t1.aumentar_temp())
print(t1.aumentar_temp())
print(t1.estado())
t2 = Termômetro(26)
print(t2.diminuir_temp())
print(t2.diminuir_temp())
print(t2.diminuir_temp())
print(t2.diminuir_temp())
print(t2.estado())'''

#13. Crie uma classe Cronometro com segundos. Implemente tic() para avançar um segundo, reiniciar() e mostrar_tempo() no formato simples.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Cronômetro:
    tempo_inicial = 0

    def __init__(self, tempo):
        self.tempo = tempo
        print(f'Cronômetro definido em [green]0:{self.tempo}[/]s.')

    def tic(self):
        self.tempo -= 1
        return f'Foi avançado 1 segundo.'
    
    def reiniciar(self):
        self.tempo = Cronômetro.tempo_inicial
        return f'O cronômetro foi reiniciado.'
    
    def mostrar_tempo(self):
        return Panel(f'[white]:timer_clock:[/] [red]0:{self.tempo}s[/]', title='Cronômetro', width=20, style='yellow')

c1 = Cronômetro(30)
print(c1.tic())
print(c1.mostrar_tempo())
print(c1.reiniciar())
print(c1.mostrar_tempo())'''

#14. Crie uma classe CarrinhoDeCompras com uma lista de itens. Implemente adicionar_item(nome, preco), remover_item(nome) e total().

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class CarrinhoDeCompras:

    def __init__(self):
        self.items = []

    def adicionar_item(self, item, preço):
        self.items.append((item, preço))
        return f'O item [green]{item}[/] no valor de [green]R${preço:,.2f}[/] foi adicionado ao carrinho de compras.'
    
    def remover_item(self, nome):
        for i, v in enumerate(self.items):
            if nome.lower() == v[0].lower():
                índice = i
                self.items.pop(índice)
                return f'O item [red]{nome}[/] foi [red]removido[/].'
        return f'O item [red]{nome}[/] não foi encontrado.'
    
    def total(self):
        items = 0
        tabela = Table(title='Total a Pagar.')
        tabela.add_column('Nome', justify='left', style='red')
        tabela.add_column('Preço',justify='left', style='blue')
        for i, v in enumerate(self.items):
            items += v[1]
            tabela.add_row(f'{i + 1} {v[0]}', f'R${v[1]:,.2f}')
        tabela.add_row('Total', f'R${items:,.2f}')
        return tabela
    
cc = CarrinhoDeCompras()
print(cc.adicionar_item('Lápis', 1.50))
print(cc.adicionar_item('Borracha', 2.00))
print(cc.total())
print(cc.remover_item('lápis'))
print(cc.total())'''

#15. Crie uma classe Playlist com nome e uma lista de músicas. Implemente métodos para adicionar música, remover música e listar todas.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Playlist:

    def __init__(self, nome):
        self.nome = nome
        self.musicas = []

    def adicionar_musica(self, nome):
        musica = nome.title()
        self.musicas.append(musica)
        return f'A música [yellow]{musica}[/] foi adicionada a sua playlist.'

    def remover_musica(self, nome):
        for i, v in enumerate(self.musicas):
            if nome.lower() == v.lower():
                indice = i
                removida = self.musicas.pop(indice)
                return f'A música [yellow]{removida}[/] foi [red]removida[/] da sua playlist.'
        return f'A música [yellow]{nome}[/] não foi encontrada na sua playlist.'

    def listar_todas(self):
        playlist = ''
        for i, v in enumerate(self.musicas):
            playlist += f'{i + 1} {v} :musical_note:\n'
        return Panel(playlist, title=f'Playlist <{self.nome}>', style='green', width=40)
    
    def lista(self):
        return self.musicas
    
p1 = Playlist('GFS')
print(p1.adicionar_musica('With You'))
print(p1.adicionar_musica('Points of Authority'))
print(p1.listar_todas())
print(p1.adicionar_musica('the little things give you away'))
print(p1.remover_musica('points of authority'))
print(p1.listar_todas())'''

#16. Crie uma classe Funcionario com nome, salario e cargo. Adicione um método aumentar_salario(percentual) e outro para exibir os dados atualizados.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Funcionário:

    def __init__(self, nome, salario, cargo):
        self.nome = nome
        self.salario = salario
        self.cargo = cargo
        print(Panel(f"""[red]Funcionário: [green]{nome.title()}[/]
Salário: [yellow]R${salario:,.2f}[/]
Cargo: [blue]{cargo.title()}[/][/]""", title='Dados do Funcionário', width=40, style='red'))

    def aumentar_salario(self, percentual):
        self.salario += (self.salario * percentual / 100)
        return f'Seu salário teve um aumento de [green]{percentual}%[/]. Salário atual: [yellow]R${self.salario:,.2f}[/]'
    
    def dados_atualizados(self):
        return Panel(f"""[red]Funcionário: [green]{self.nome.title()}[/]
Novo Salário: [yellow]R${self.salario:,.2f}[/]
Cargo: [blue]{self.cargo.title()}[/][/]""", title='Dados Atualizados', width=40, style='red')
    
f1 = Funcionário('gustavo', 2_500, 'analista de dados')
print(f1.aumentar_salario(15))
print(f1.dados_atualizados())'''

#17. Crie uma classe Jogo com nome, jogador e pontuacao. Adicione métodos para somar pontos, perder pontos sem deixar a pontuação negativa, e reiniciar a partida.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Jogo:

    def __init__(self, nome, jogador, pontuacao):
        self.nome = nome.title()
        self.nick = jogador
        self.pontos = pontuacao
        print(Panel(f"""[red]Nome: [green]{self.nome}[/]
Jogador: [yellow]<{self.nick}>[/]
Pontuação: [blue]{self.pontos} pontos[/][/]""", title='Dados do Funcionário', width=40, style='purple'))

    def somar_pontos(self):
        self.pontos += 5
        return f'Você ganhou [green]5 pontos[/] pela vitória! Agora você tem [yellow]{self.pontos} pontos![/]'
    
    def perder_pontos(self):
        self.pontos -= 5
        if self.pontos <= 0:
            self.pontos = 0
            return f'[blue]Você tem 0 pontos acumulados![/]'
        else:
            return f'Você perdeu [red]5 pontos[/] pela derrota! Agora você tem [yellow]{self.pontos} pontos![/]'
        
    def reiniciar_partida(self):
        self.pontos = 0
        return f'A partida foi reiniciada. Sua pontuação agora é [blue]{self.pontos} pontos[/].'
        
j1 = Jogo('gustavo', 'sg', 8)
print(j1.perder_pontos())
print(j1.perder_pontos())
print(j1.reiniciar_partida())'''

#18. Crie uma classe EstoqueProduto com nome, quantidade e preco_unitario. Implemente entrada e saída de estoque com validação para não permitir quantidade negativa.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class EstoqueProduto:

    def __init__(self, nome, quant, preco_uni):
        self.nome = nome.title()
        self.qtd = quant
        self.preco = preco_uni

    def entrada(self, qtd):
        if qtd <= 0:
            return f'Quantidade inválida para entrada.'
        else:
            self.qtd += qtd
            return f'Mais {qtd} unidades foram adicionadas ao estoque do produto. Estoque atual: {self.qtd} unidades.'

    def saída(self, qtd):
        if qtd <= 0:
            return f'Quantidade inválida para saída.'
        elif qtd > self.qtd:
            return f'Quantidade pedida está acima do estoque para o produto {self.nome}. Estoque atual: {self.qtd} unidades.'
        else:
            self.qtd -= qtd
            return f'{qtd} unidades retiradas do estoque. Estoque atual: {self.qtd} unidades.'
            
    p1 = EstoqueProduto('lápis', 12, 2.50)
    print(p1.saída(5))
    print(p1.saída(4))
    print(p1.saída(4))
    print(p1.entrada(8))
    print(p1.entrada(3))'''

#19. Crie uma classe Pet com nome, especie e energia. Adicione métodos brincar(), comer() e dormir(), modificando a energia de forma coerente.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Pet:

    def __init__(self, nome, especie, energia):
        self.nome = nome.title()
        self.especie = especie.title()
        self.energia_max = energia
        self.energia_atual = energia
        print(Panel(f"""[red]Nome do Pet: [green]{self.nome}[/]
Espécie: [yellow]<{self.especie}>[/]
Energia Atual: [blue]{self.energia_atual} pontos[/]""", title='Dados do Pet', width=40, style='purple'))

    def brincar(self):
    self.energia_atual -= 10
    if self.energia_atual < 0:
        self.energia_atual = 0

    if self.energia_atual >= 20:
        return f'{self.nome} brincou bastante e ainda está com boa energia.'
    elif self.energia_atual >= 10:
        return f'{self.nome} brincou e agora seria bom comer um pouco.'
    else:
        return f'{self.nome} está cansado e precisa descansar.'

    def comer(self):
        self.energia_atual += 7
        if self.energia_atual > self.energia_max:
            self.energia_atual = self.energia_max
        return f'{self.nome} comeu e agora está com [yellow]{self.energia_atual}[/] pontos de energia.'

    def dormir(self):
        self.energia_atual += 15
        if self.energia_atual > self.energia_max:
            self.energia_atual = self.energia_max
        return f'{self.nome} dormiu e agora está com [yellow]{self.energia_atual}[/] pontos de energia.'

p1 = Pet('Lion', 'caramelo', 30)
print(p1.brincar())
print(p1.brincar())
print(p1.comer())
print(p1.dormir())'''

#20. Crie uma classe Cinema com filme, capacidade e ingressos_vendidos. Implemente vender_ingresso() e lugares_disponiveis().

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Cinema:

    def __init__(self, filme, capacidade, ingressos_vendidos):
        self.filme = filme.title()
        self.cap_total = capacidade
        self.vendidos = ingressos_vendidos

    def vender_ingressos(self, qtd):
        if qtd <= 0:
            return f'Quantidade inválida.'
        elif self.vendidos + qtd > self.cap_total:
            return f'Não há lugares suficientes para vender {qtd} ingresso(s).'
        else:
            self.vendidos += qtd
            return f'Você comprou {qtd} ingresso(s) para o filme {self.filme}.'

    def lugares_disponiveis(self):
        return f'Ainda há {self.cap_total - self.vendidos} lugar(es) disponíveis para o filme {self.filme}.'
    
c1 = Cinema('Interestelar', 50, 45)
print(c1.lugares_disponíveis())
print(c1.vender_ingressos(2))'''

#21. Crie uma classe Curso com nome e lista de alunos. Adicione métodos para matricular aluno, cancelar matrícula e mostrar quantidade de matriculados.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Curso:

    def __init__(self, nome):
        self.curso = nome.title()
        self.alunos = []

    def matricular_aluno(self, aluno):
        self.alunos.append(aluno.title())
        return f'Aluno [yellow]{aluno.title()}[/] está matriculado no curso [blue]{self.curso}[/].'

    def cancelar_matricula(self, aluno):
        for a in self.alunos:
            if a.lower() == aluno.lower():
                self.alunos.remove(a)
                return f'ALuno [yellow]{aluno.title()}[/] teve a matrícula cancelada no curso [blue]{self.curso}[/].'
        return f'Não foi encontrado o aluno na lista de alunos.'

    def mostrar_matriculados(self):
        lista = ''
        for i, v in enumerate(self.alunos):
            lista += f'{i+1}. {v} :open_book:\n'
        return Panel(lista, title='Alunos MAtriculados', width=40, style='green')
    
a1 = Curso('T.I.')
print(a1.matricular_aluno('gustavo'))
print(a1.matricular_aluno('ferreira'))
print(a1.matricular_aluno('sodré'))
print(a1.mostrar_matriculados())
print(a1.cancelar_matricula('ferreira'))
print(a1.mostrar_matriculados())'''

#22. Crie uma classe Postagem com autor, texto e curtidas. Adicione métodos curtir(), editar_texto() e exibir().

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Postagem:
    
    def __init__(self, autor, texto = '', curtidas = 0):
        self.autor = autor.title()
        self.texto = texto.capitalize()
        self.curtidas = curtidas

    def curtir(self, nome):
        self.curtidas += 1
        return f'{nome.title()} curtiu sua postagem. :+1:'

    def editar_texto(self):
        novo_texto = str(input(f'Texto Original: {self.texto}\nNovo Texto: '))
        self.texto = novo_texto.capitalize()
        return f'Texto editado com sucesso!'

    def exibir(self):
        return Panel(f"""[purple]Autor da Postagem: [red]{self.autor}[/]
Legenda: [yellow]{self.texto}[/]
Curtidas: [green]{self.curtidas} curtidas[/][/]""", title='Postagem do Feed', width=50, style='blue')

p1 = Postagem('gustavo', 'olá, mundo!')
print(p1.curtir('ferreira'))
print(p1.curtir('sodré'))
print(p1.exibir())
print(p1.editar_texto())
print(p1.exibir())'''

#23. Crie uma classe Bateria com nivel de 0 a 100. Implemente métodos para carregar e descarregar respeitando esses limites.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Bateria:

    def __init__(self, nivel):
        self.nivel_atual = nivel
        self.minimo = 0
        self.maximo = 100

    def carregar(self, tempo):
        if tempo < 15:
            self.nivel_atual += 10
            if self.nivel_atual >= self.maximo:
                self.nivel_atual = self.maximo
                return f'Bateria Carregada 100%. Retire da tomada.'
            else:
                return f'Bateria com {self.nivel_atual}%'
        elif 15 <= tempo < 30:
            self.nivel_atual += 20
            if self.nivel_atual >= self.maximo:
                self.nivel_atual = self.maximo
                return f'Bateria Carregada 100%. Retire da tomada.'
            else:
                return f'Bateria com {self.nivel_atual}%'
        elif 30 <= tempo < 45:
            self.nivel_atual += 30
            if self.nivel_atual >= self.maximo:
                self.nivel_atual = self.maximo
                return f'Bateria Carregada 100%. Retire da tomada.'
            else:
                return f'Bateria com {self.nivel_atual}%'
        elif 45 <= tempo < 60:
            self.nivel_atual += 45
            if self.nivel_atual >= self.maximo:
                self.nivel_atual = self.maximo
                return f'Bateria Carregada 100%. Retire da tomada.'
            else:
                return f'Bateria com {self.nivel_atual}%'
        else:
            self.nivel_atual += 60
            if self.nivel_atual >= self.maximo:
                self.nivel_atual = self.maximo
                return f'Bateria Carregada 100%. Retire da tomada.'
            else:
                return f'Bateria com {self.nivel_atual}%'

    def descarregar(self, tempo):
        if tempo < 15:
            self.nivel_atual -= 10
            if self.nivel_atual <= self.minimo:
                self.nivel_atual = self.minimo
                return f'Bateria descarregada. Carregue o celular.'
            else:
                return f'Bateria com {self.nivel_atual}%'
        elif 15 <= tempo < 30:
            self.nivel_atual -= 20
            if self.nivel_atual <= self.minimo:
                self.nivel_atual = self.minimo
                return f'Bateria descarregada. Carregue o celular.'
            else:
                return f'Bateria com {self.nivel_atual}%'
        elif 30 <= tempo < 45:
            self.nivel_atual -= 30
            if self.nivel_atual <= self.minimo:
                self.nivel_atual = self.minimo
                return f'Bateria descarregada. Carregue o celular.'
            else:
                return f'Bateria com {self.nivel_atual}%'
        elif 45 <= tempo < 60:
            self.nivel_atual -= 45
            if self.nivel_atual <= self.minimo:
                self.nivel_atual = self.minimo
                return f'Bateria descarregada. Carregue o celular.'
            else:
                return f'Bateria com {self.nivel_atual}%'
        else:
            self.nivel_atual -= 60
            if self.nivel_atual <= self.minimo:
                self.nivel_atual = self.minimo
                return f'Bateria descarregada. Carregue o celular.'
            else:
                return f'Bateria com {self.nivel_atual}%'
            
b1 = Bateria(59)
print(b1.descarregar(23))
print(b1.carregar(30))'''

#24. Crie uma classe Elevador com andar_atual e total_andares. Adicione métodos para subir, descer e exibir o andar atual, sem ultrapassar os limites.

'''from time import sleep
from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Elevador:

    def __init__(self, andar_atual, total_andares):
        self.atual = andar_atual
        self.total = total_andares

    def subir(self, andar):
        if self.atual < andar:
            for a in range(self.atual, andar + 1):
                print(f'{a}° Andar')
                sleep(1)
            self.atual = andar
            return 'Você chegou no seu andar.'

    def descer(self, andar):
        if self.atual > andar:
            for a in range(self.atual, andar - 1, -1):
                print(f'{a}° Andar')
                sleep(1)
            self.atual = andar
            return 'Você chegou no seu andar.'

    def exibir_andar_atual(self):
        return f'O elevador está parado no {self.atual}° Andar do prédio.'

e1 = Elevador(8, 16)
print(e1.subir(14))
print(e1.descer(4))'''

#25. Crie uma classe Biblioteca que armazene uma lista de objetos da classe Livro. Implemente métodos para adicionar livro, buscar por título e listar livros cadastrados.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Livro:

    def __init__(self, título = '', autor = '', páginas = 0):
        self.titulo = título.title()
        self.autor = autor.title()
        self.paginas = páginas

    def resumo(self):
        return Panel(f'O livro [white on red]{self.titulo}[/], do autor [blue]{self.autor}[/], contém [yellow]{self.paginas} páginas[/].', title='Principais Informações', width=55, style='green')
    

l1 = Livro('Vencer na Vida', 'Gustavo Sodré', 120)
l2 = Livro('Análise de dados', 'john titor', 65)

class Bibiloteca:

    def __init__(self):
        self.livros = []

    def adicionar_livro(self, livro):
        self.livros.append(livro)
        return f'O livro [yellow]{livro.titulo}[/] foi adicionado à biblioteca.'

    def buscar_titulo(self, nome):
        for livro in self.livros:
            if nome.lower() == livro.titulo.lower():
                return livro.resumo()
        return f'O livro [red]{nome}[/] não foi encontrado.'

    def listar_livros(self):
        if not self.livros:
            return f'A biblioteca está vazia.'
        texto = ''
        for i, livro in enumerate(self.livros):
            texto += f'[red]{i + 1}. {livro.titulo} - {livro.autor}[/]\n'
        return Panel(texto, title='Livros Cadastrados', style='blue', width=50)

b1 = Bibiloteca()
print(b1.adicionar_livro(l1))
print(b1.adicionar_livro(l2))
print(b1.listar_livros())
print(b1.buscar_titulo('vencer na vida'))'''

#Exercícios difíceis
#Os 5 exercícios difíceis ainda evitam os pilares formais, mas exigem modelagem melhor, interação entre classes e maior controle de estado. Eles são difíceis não por teoria avançada, mas porque pedem mais organização mental.

#26. Crie um sistema com as classes Cliente, Produto e Pedido. Um pedido deve armazenar cliente, itens comprados e permitir calcular o valor total.

'versão original'

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Cliente:

    def __init__(self, nome, cpf):
        self.nome = nome.title()
        self.cpf = cpf
        print(f'Nome: {self.nome}\nCPF: {self.cpf}')

class Produto:

    def __init__(self):
        self.produtos = {}

    def adicionar_produto(self, item, valor):
        self.produtos[item.title()] = valor
        return self.produtos

class Pedido:

    def __init__(self):
        self.pedido = {}
    
    def ver_pedido(self, cliente, produtos):
        total = 0
        self.pedido[cliente.cpf] = produtos.produtos
        tabela = Table(title=f'Pedido no CPF {cliente.cpf}.')
        tabela.add_column('Produto', justify='left', style='red')
        tabela.add_column('Preço',justify='left', style='blue')
        for k, v in self.pedido.items():
            for i, (nome, preco) in enumerate(v.items()):
                total += preco
                tabela.add_row(f'{i + 1}. {nome}', f'R${preco:,.2f}')
            tabela.add_row('Total', f'R${total:,.2f}')
        return tabela


c1 = Cliente('gustavo', '000.000.000-00')
p1 = Produto()
print(p1.adicionar_produto('caneta', 2.50))
print(p1.adicionar_produto('lápis', 1.50))
print(p1.adicionar_produto('borracha', 2.00))
print(p1.adicionar_produto('corretivo', 3.00))
pd1 = Pedido()
print(pd1.ver_pedido(c1, p1))'''

'2ª versão'

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome.title()
        self.cpf = cpf

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome.title()
        self.preco = preco

class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self.itens = []

    def adicionar_item(self, produto):
        self.itens.append(produto)
        return f'{produto.nome} adicionado(a).'

    def ver_pedido(self):
        total = 0
        tabela = Table(title=f'Pedido no CPF {self.cliente.cpf}.')
        tabela.add_column('Produto', justify='left', style='red')
        tabela.add_column('Preço',justify='left', style='blue')
        for i, produto in enumerate(self.itens):
            total += produto.preco
            tabela.add_row(f'{i + 1}. {produto.nome}', f'R${produto.preco:,.2f}')
        tabela.add_row('Total', f'R${total:,.2f}')
        return tabela
    
c1 = Cliente('gustavo', '000.000.000-00')
p1 = Produto('caneta', 2.50)
p2 = Produto('lápis', 1.50)
p3 = Produto('borracha', 2.00)
p4 = Produto('corretivo', 3.00)
pd1 = Pedido(c1)
print(pd1.adicionar_item(p1))
print(pd1.adicionar_item(p2))
print(pd1.adicionar_item(p3))
print(pd1.adicionar_item(p4))
print(pd1.ver_pedido())'''

#27. Crie um sistema com as classes Aluno e Turma. A turma deve armazenar vários alunos e ter métodos para calcular média geral, maior nota e listar aprovados.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Aluno:

    def __init__(self, nome, nota):
        self.nome:str = nome.strip().title()
        self.nota:float = nota
        
class Turma:

    def __init__(self):
        self.turma:dict = {'Alunos': [], 'Notas': []}

    def adicionar_aluno(self, aluno):
        self.turma['Alunos'].append(aluno.nome)
        self.turma['Notas'].append(aluno.nota)
        return self.turma
    
    def media_turma(self):
        media = sum(self.turma['Notas']) / len(self.turma['Notas'])
        return f'A média das notas da turma é {media:.2f}.'
    
    def maior_nota(self):
        return f"A maior nota da turma foi {max(self.turma['Notas'])}."
    
    def aprovados(self):
        alunos = []
        tabela = Table(title=f'Alunos Aprovados.')
        tabela.add_column('Aluno', justify='left', style='red')
        tabela.add_column('Nota',justify='left', style='blue')
        for a, n in zip(self.turma['Alunos'], self.turma['Notas']):
            alunos.append((a, n))
        for i, v in enumerate(alunos):
            if v[1] >= 7.0:
                tabela.add_row(f'{v[0]}', f'{v[1]}')
        return tabela


a1 = Aluno('a', 9.0)
a2 = Aluno('b', 8.5)
t1 = Turma()
print(t1.adicionar_aluno(a1))
print(t1.adicionar_aluno(a2))
print(t1.media_turma())
print(t1.maior_nota())
print(t1.aprovados())'''

'2ª versão'

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()


class Aluno:
    def __init__(self, nome, nota):
        self.nome = nome.strip().title()
        self.nota = nota


class Turma:
    def __init__(self):
        self.alunos = []

    def adicionar_aluno(self, aluno):
        self.alunos.append(aluno)
        return f'Aluno {aluno.nome} adicionado à turma.'

    def media_turma(self):
        if not self.alunos:
            return 'A turma está vazia.'
        media = sum(aluno.nota for aluno in self.alunos) / len(self.alunos)
        return f'A média das notas da turma é {media:.2f}.'

    def maior_nota(self):
        if not self.alunos:
            return 'A turma está vazia.'
        maior = max(aluno.nota for aluno in self.alunos)
        return f'A maior nota da turma foi {maior}.'

    def aprovados(self):
        tabela = Table(title='Alunos Aprovados')
        tabela.add_column('Aluno', justify='left', style='red')
        tabela.add_column('Nota', justify='left', style='blue')
        for aluno in self.alunos:
            if aluno.nota >= 7.0:
                tabela.add_row(aluno.nome, f'{aluno.nota}')
        return tabela
    
    
a1 = Aluno('a', 9.0)
a2 = Aluno('b', 8.5)
t1 = Turma()
print(t1.adicionar_aluno(a1))
print(t1.adicionar_aluno(a2))
print(t1.media_turma())
print(t1.maior_nota())
print(t1.aprovados())'''

#28. Crie uma classe Agenda que armazene objetos da classe Contato. Cada contato terá nome, telefone e email. A agenda deve permitir adicionar, remover, buscar e listar contatos em ordem alfabética.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Contato:

    def __init__(self, nome, telefone, email):
        self.nome:str = nome.strip().title()
        self.telefone:str = telefone
        self.email:str = email

class Agenda:

    def __init__(self):
        self.agenda = {}

    def adicionar_contato(self, contato):
        self.agenda[contato.nome] = [contato.telefone, contato.email]
        return f'Contato adicionado com sucesso!'
    
    def remover_contato(self, contato):
        if contato.nome in self.agenda:
            self.agenda.pop(contato.nome)
            return f'Contato removido com sucesso!'
        return f'Contato não encontrado!'
    
    def buscar_contato(self, nome):
        if self.agenda:
            for k, v in self.agenda.items():
                if nome.strip().lower() == k.lower():
                    return f'[blue]{k}[/]: [yellow]{v[0]}[/] | [green]{v[1]}[/]\n'
        return f'Contato não encontrado!'

    def listar_contatos(self):
        lista = ''
        for k, v in sorted(self.agenda.items()):
            lista += f'[blue]{k}[/]: [yellow]{v[0]}[/] | [green]{v[1]}[/]\n'
        return Panel(lista, title='Agenda Telefônica', width=60, style='red')

    
c1 = Contato('gustavo', '(00)00000-0000', 'example1@mail.com')
c2 = Contato('ferreira', '(11)11111-1111', 'example2@mail.com')
c3 = Contato('sodré', '(22)22222-2222', 'example3@mail.com')
a1 = Agenda()
print(a1.adicionar_contato(c1))
print(a1.adicionar_contato(c2))
print(a1.adicionar_contato(c3))
print(a1.remover_contato(c1))
print(a1.remover_contato(c1))
print(a1.listar_contatos())
print(a1.buscar_contato(' ferreira '))'''

'2ª versão'

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Contato:

    def __init__(self, nome, telefone, email):
        self.nome:str = nome.strip().title()
        self.telefone:str = telefone
        self.email:str = email

class Agenda:

    def __init__(self):
        self.agenda = {}

    def adicionar_contato(self, contato):
        self.agenda[contato.nome] = contato
        return 'Contato adicionado com sucesso!'
    
    def remover_contato(self, contato):
        if contato.nome in self.agenda:
            self.agenda.pop(contato.nome)
            return 'Contato removido com sucesso!'
        return 'Contato não encontrado!'
    
    def buscar_contato(self, nome):
        for k, contato in self.agenda.items():
            if nome.strip().lower() == k.lower():
                return f'[blue]{contato.nome}[/]: [yellow]{contato.telefone}[/] | [green]{contato.email}[/]'
        return 'Contato não encontrado!'

    def listar_contatos(self):
        lista = ''
        for k, contato in sorted(self.agenda.items()):
            lista += f'[blue]{contato.nome}[/]: [yellow]{contato.telefone}[/] | [green]{contato.email}[/]\n'
        return Panel(lista, title='Agenda Telefônica', width=60, style='red')
    
c1 = Contato('gustavo', '(00)00000-0000', 'example1@mail.com')
c2 = Contato('ferreira', '(11)11111-1111', 'example2@mail.com')
c3 = Contato('sodré', '(22)22222-2222', 'example3@mail.com')
a1 = Agenda()
print(a1.adicionar_contato(c1))
print(a1.adicionar_contato(c2))
print(a1.adicionar_contato(c3))
print(a1.remover_contato(c1))
print(a1.remover_contato(c1))
print(a1.listar_contatos())
print(a1.buscar_contato(' ferreira '))'''

#29. Crie um sistema com as classes Filme e Locadora. A locadora deve cadastrar filmes, emprestar, devolver e informar quais estão disponíveis e quais estão alugados.

'''from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Filme:

    def __init__(self, nome, ano, diretor):
        self.nome:str = nome.strip().title()
        self.ano:int = ano
        self.diretor:str = diretor.strip().title()

class Locadora:

    def __init__(self):
        self.locadora = {}

    def cadastrar_filme(self, filme):
        self.locadora[filme] = 'Disponível'
        return f'Filme cadastrado com sucesso!'
    
    def emprestar_filme(self, filme):
        if filme not in self.locadora:
            return 'Filme não encontrado no catálogo.'
        if self.locadora[filme] == 'Alugado':
            return 'Filme já está alugado.'
        self.locadora[filme] = 'Alugado'
        return 'Filme está alugado para um cliente.'

    def devolver_filme(self, filme):
        if filme not in self.locadora:
            return 'Filme devolvido não pertence ao catálogo.'
        if self.locadora[filme] == 'Disponível':
            return 'Filme já está disponível na locadora.'
        self.locadora[filme] = 'Disponível'
        return 'Filme devolvido à locadora.'
    
    def alugados_disponiveis(self):
        catálogo = ''
        for k, v in self.locadora.items():
            if v == 'Disponível':
                catálogo += f':cd: [green]{k.nome} - {k.ano} - {k.diretor}: {v}[/]\n'
            else:
                catálogo += f':cd: [red]{k.nome} - {k.ano} - {k.diretor}: {v}[/]\n'
        return Panel(catálogo, title='Catálogo de Filmes', width=70, style='blue')
    
f1 = Filme('coringa', 2019, 'todd philips')
f2 = Filme('interestelar', 2014, 'christopher nolan')
f3 = Filme('ilha do medo', 2014, 'martin scorcese')
f4 = Filme('o iluminado', 1987, 'kubrick')
f5 = Filme('the batman', 2022, 'matt reeves')
l1 = Locadora()
print(l1.cadastrar_filme(f1))
print(l1.cadastrar_filme(f2))
print(l1.cadastrar_filme(f3))
print(l1.cadastrar_filme(f4))
print(l1.cadastrar_filme(f5))
print(l1.emprestar_filme(f1))
print(l1.emprestar_filme(f2))
print(l1.emprestar_filme(f2))
print(l1.devolver_filme(f1))
print(l1.devolver_filme(f4))
print(l1.alugados_disponiveis())'''

#30. Crie um jogo de batalha simples com a classe Personagem. Cada personagem deve ter nome, vida, ataque e defesa. Implemente métodos para atacar outro personagem, receber dano e verificar se foi derrotado. Depois, crie uma segunda classe Arena para controlar uma luta entre dois personagens por turnos.

'''from time import sleep
from rich import print
from rich.traceback import install
from rich.panel import Panel
from rich import inspect
from rich.table import Table
install()

class Personagem:

    def __init__(self, nome, vida, ataque, defesa):
        self.nome:str = nome.strip().title()
        self.vida:int = vida
        self.ataque:int = ataque
        self.defesa:int = defesa

    def atacar(self, personagem):
        dano = self.ataque - personagem.defesa
        if dano > 0:
            return personagem.receber_dano(dano, self)
        return f'Ataque bloqueado! {personagem.nome} não sofreu dano.'

    def receber_dano(self, dano, atacante):
        self.vida -= dano
        if self.vida <= 0:
            self.vida = 0
        return f'Dano recebido! {atacante.nome} causou {dano} de dano em {self.nome}.'
    
    def foi_derrotado(self):
        return self.vida == 0

    def status(self):
        return Panel(f'[green]Nome: [yellow]{self.nome}[/]\nVida: [yellow]{self.vida}[/]\nAtaque: [yellow]{self.ataque}[/]\nDefesa: [yellow]{self.defesa}[/][/]', title='Ficha', width=30, style='blue')
    

class Arena:

    def __init__(self, personagem1, personagem2):
        self.p1 = personagem1
        self.p2 = personagem2

    def iniciar_luta(self):
        turno = 1

        while not self.p1.foi_derrotado() and not self.p2.foi_derrotado():
            print(f'\n[bold blue]Turno {turno}[/]')

            print(self.p1.atacar(self.p2))
            if self.p2.foi_derrotado():
                print(f'[red]{self.p2.nome} foi derrotado![/]')
                print(f'[green]{self.p1.nome} venceu a batalha![/]')
                break

            print(self.p2.atacar(self.p1))
            if self.p1.foi_derrotado():
                print(f'[red]{self.p1.nome} foi derrotado![/]')
                print(f'[green]{self.p2.nome} venceu a batalha![/]')
                break

            turno += 1
            sleep(1.5)


p1 = Personagem('a', 30, 18, 12)
p2 = Personagem('b', 30, 21, 9)
arena = Arena(p1, p2)
arena.iniciar_luta()
print(p1.status())
print(p2.status())'''