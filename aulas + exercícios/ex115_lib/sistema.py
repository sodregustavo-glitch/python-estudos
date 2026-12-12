from lib.interface import *
from lib.arquivo.arquivo import *
from time import sleep

arq = 'dados.txt'
if not arquivoExiste(arq):
    criarArquivo(arq)

while True:
    resposta = menu(['Ver Pessoas Cdastradas', 'Cadastrar Nova Pessoa', 'Sair do Sistema'])
    if resposta == 1:
        lerArquivo(arq)
    elif resposta == 2:
        cabeçalho('Novo Cadastro')
        nome = validacao_de_nome('Nome: ', 'Nome Inválido. Tente Novamente.', 'Nome Cadastrado.')
        idade = validacao_de_numero(int, 'Idade: ', 'Idade fora do escopo do programa.', 'Idade Cadastrada.', 0, 120)
        cadastrar(arq, nome, idade)
    elif resposta == 3:
        cabeçalho('Saindo do Sistema... Até Logo!!!')
        break
    sleep(2)