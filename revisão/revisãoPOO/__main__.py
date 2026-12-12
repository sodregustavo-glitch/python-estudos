from pacotesPOO import *

#Herança
#10 fáceis
#Crie uma classe Animal com nome e idade, e um método apresentar(). Depois crie Cachorro e Gato herdando de Animal e teste a reutilização dos atributos.

'''def main():
    c1 = Cachorro('Cachorro', 3)
    print(c1.apresentar())
    g1 = Gato('Gato', 6)
    print(g1.apresentar())

if __name__ == '__main__':
    main()'''

#Crie uma classe Veiculo com marca e modelo. Depois crie Carro com atributo extra portas e Moto com atributo extra cilindradas.

'''def main():
    c1 = Carro('Lamborghini', 'Gallardo', 2)
    print(c1.apresentar())
    m1 = Moto('Ducati', 'Desmocedici RR', 999)
    print(m1.apresentar())

if __name__ == '__main__':
    main()'''

#Crie uma classe Pessoa com nome e cpf. Depois crie Aluno adicionando matricula.

'''def main():
    a1 = Aluno('gustavo', '012.345.678-90', 'python3')
    print(a1.apresentar())

if __name__ == '__main__':
    main()'''

#Crie uma classe Funcionario com nome e salario. Depois crie Gerente com atributo setor.

'''def main():
    f1 = Gerente('gustavo', 10_000, 'T.I.')
    print(f1.apresentar())

if __name__ == '__main__':
    main()'''

#Crie uma classe Produto com nome e preco. Depois crie ProdutoPerecivel com data_validade.

'''def main():
    p1 = ProdutoPerecível('Chocolate', 3.50, 2026, 6, 14)
    print(p1.data_validade())
    p2 = ProdutoPerecível('Lasanha de Microondas', 25.5, 2026, 12, 21)
    print(p2.data_validade())

if __name__ == '__main__':
    main()'''

#Crie uma classe Conta com numero e saldo. Depois crie ContaCorrente com limite.

'''def main():
    cc1 = ContaCorrente(111, 2_500)
    print(cc1.numero)
    print(cc1.saldo)
    print(cc1.limite)

if __name__ == '__main__':
    main()'''

#Crie uma classe Midia com titulo. Depois crie Livro com autor e Filme com diretor.

'''def main():
    l1 = Livro('a batalha do apocalipse', 'eduardo spohr')
    print(l1.apresentar())
    f1 = Filme('interestelar', 'christopher nolan')
    print(f1.apresentar())

if __name__ == '__main__':
    main()'''

#Crie uma classe Dispositivo com marca. Depois crie Notebook e Smartphone adicionando atributos próprios.

'''def main():
    n1 = Notebook('lenovo', 'thinkpad x1', 2026)
    print(n1.apresentar())
    s1 = Smartphone('samsung', 'galaxy s26 ultra', 2026)
    print(s1.apresentar())

if __name__ == '__main__':
    main()'''

#Crie uma classe Ingresso com valor. Depois crie IngressoVIP com adicional de taxa.

'''def main():
    i1 = IngressoVIP(45.5)
    print(i1.apresentar())

if __name__ == '__main__':
    main()'''

#Crie uma classe FormaPagamento com valor. Depois crie Pix e Cartao com campos específicos.

'''def main():
    c1 = Cartão(124)
    #print(c1.pagamento())
    c2 = Pix(124)
    print(c2.pagamento())

if __name__ == '__main__':
    main()'''

#10 médios
#Crie uma classe Funcionario com método calcular_bonus(). Depois crie Analista, Supervisor e Diretor, cada um herdando e sobrescrevendo o cálculo.

'''def main():
    try:
        a = Analista('gustavo', 'analista de dados', 3_500)
        s = Supervisor('ferreira', 'big data', 5_000)
        d = Diretor('sodré', 'machine learning', 10_000)
        print(a.calcular_bonus())
        print(s.calcular_bonus())
        print(d.calcular_bonus())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Pessoa com método dados_basicos(). Depois crie Professor e Aluno, adicionando comportamentos próprios.

'''def main():
    try:
        p = Professor('gustavo', '000.000.000-00', '25-07-1997', 'análise de dados')
        print(p.dados_basicos())
        print(p.trabalhar())
        a = Aluno('ferreira', '111.111.111-11', '13-08-1995', 'python')
        print(a.dados_basicos())
        print(a.estudar())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe ContaBancaria com depositar() e sacar(). Depois crie ContaPoupanca com rendimento e ContaCorrente com taxa por saque.

'''def main():
    try:
        cp = ContaPoupança('gustavo', 111, 15_000)
        print(cp.rendimento())
        print(cp.saldo)
        cc = ContaCorrente('ferreira', 333, 10_000)
        print(cc.sacar(1_500))
        print(cc.saldo)
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Veiculo com acelerar() e frear(). Depois crie CarroEletrico herdando de Veiculo e adicionando nivel_bateria.

'''def main():
    try:
        ce = CarroElétrico('tesla', 'model s')
        print(ce.acelerar(60))
        print(ce.acelerar(85))
        print(ce.frear(45))
        print(ce.nível_bateria())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Usuario com nome e email. Depois crie Administrador com permissão extra para remover usuários.

'''def main():
    try:
        a = Adminiastrador('gustavo', 'gustavo@email.com')
        print(a.dados_usuário())
        print(a.remover_usuários())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Documento com titulo e conteudo. Depois crie Relatorio e Contrato, cada um com um método extra de resumo.

'''def main():
    try:
        rel = Relatório('Vendas 2026', 'As vendas foram altas no segundo trimestre de 2026', 'Gustavo')
        print(rel.resumo())
        con = Contrato('Contrado de vendas 2026', 'Cláusula 1: ...', 'Empresa A e Empresa B')
        print(con.resumo())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Animal com método emitir_som(). Depois crie subclasses diferentes e teste a chamada do mesmo método em objetos diferentes.

'''def main():
    try:
        g1 = Gato('Gustavo')
        print(g1.emitir_som())
        c1 = Cachorro('Ferreira')
        print(c1.emitir_som())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Pedido com codigo e valor_total. Depois crie PedidoOnline com frete e PedidoLoja com retirada_local.

#Crie uma classe Pessoa e use herança para criar Cliente com senha criptografada em SHA-256 no cadastro.

#Crie uma classe Arquivo com nome e tamanho. Depois crie Imagem, Video e DocumentoTexto com atributos específicos.

#10 difíceis
#Crie uma classe ContaBase e as subclasses ContaCorrente, ContaPoupanca e ContaSalario, cada uma com regras diferentes de saque, taxa e rendimento.

#Crie uma classe UsuarioSistema com senha armazenada como hash SHA-256. Depois crie UsuarioComum e Administrador, sendo que só o administrador pode listar logs do sistema.

#Crie uma classe Funcionario e subclasses Horista, Assalariado e Comissionado, cada uma com cálculo salarial próprio e herança bem aproveitada.

#Crie uma classe Transporte e subclasses Onibus, Taxi e BicicletaAlugada, com cálculo de custo de viagem diferente.

#Crie uma classe Personagem e subclasses Guerreiro, Mago e Arqueiro, cada uma herdando atributos base e acrescentando regras de ataque.

#Crie uma classe Assinatura e subclasses PlanoBasico, PlanoPremium e PlanoEmpresarial, com benefícios herdados e ampliados.

#Crie uma classe Imovel e subclasses Casa, Apartamento e Terreno, cada uma com cálculo de imposto diferente.

#Crie uma classe Pagamento e subclasses Boleto, Pix e CartaoCredito, com validações específicas em cada uma.

#Crie uma classe Notificacao e subclasses Email, SMS e Push, todas herdando dados comuns e redefinindo como “enviam”.

#Crie uma hierarquia com Pessoa > Funcionario > GerenteRegional, usando herança multinível e métodos herdados em cada nível.

#Abstração
#10 fáceis
#Crie uma classe abstrata Forma usando ABC, com método abstrato area(). Implemente Quadrado e Retangulo.

'''def main():
    f1 = Quadrado(4, 4)
    print(f1.area())
    f2 = Retângulo(5, 3)
    print(f2.area())

if __name__ == '__main__':
    main()'''

#Crie uma classe abstrata Animal com método abstrato emitir_som(). Implemente Cachorro e Gato.

'''def main():
    g1 = Gato('Gustavo')
    print(g1.emitir_som())
    c1 = Cachorro('Ferreira')
    print(c1.emitir_som())

if __name__ == '__main__':
    main()'''

#Crie uma classe abstrata Pagamento com método abstrato pagar(). Implemente Pix e Boleto.

'''def main():
    p1 = Pix(5_000)
    print(p1.pagar())
    b1 = Boleto(3_500)
    print(b1.pagar())

if __name__ == '__main__':
    main()'''

#Crie uma classe abstrata Documento com método abstrato resumir(). Implemente Artigo e Livro.

'''def main():
    a1 = Artigo('Teoria das escolhas', 23, 'Ferreira')
    print(a1.resumir())
    l1 = Livro('escolhas erradas', 53, 'gustavo')
    print(l1.resumir())

if __name__ == '__main__':
    main()'''

#Crie uma classe abstrata Funcionario com método abstrato calcular_salario(). Implemente Mensalista e Horista.

'''def main():
    f1 = FuncionárioHorista('José da Silva', 25, 250)
    f1.calcular_salario()
    print(f1.analisar_salario())

    f2 = FuncionárioMensalista('Maria de Souza', 8_500)
    f2.calcular_salario()
    print(f2.analisar_salario())

if __name__ == '__main__':
    main()'''

#Crie uma classe abstrata Midia com método abstrato reproduzir(). Implemente Musica e Video.

'''def main():
    cd = Música('Hybrid Theory', 'CD', 0, 37, 45)
    print(cd.reproduzir())
    dvd = Vídeo('Live In Texas', 'dvd', 1, 11, 0)
    print(dvd.reproduzir())

if __name__ == '__main__':
    main()'''

#Crie uma classe abstrata Veiculo com método abstrato mover(). Implemente Carro e Barco.

'''def main():
    c = Carro('lamborghini', 'gallardo')
    print(c.mover())
    b = Barco('schaefer yachts', 'phanton')
    print(b.mover())

if __name__ == '__main__':
    main()'''

#Crie uma classe abstrata Notificacao com método abstrato enviar(). Implemente Email e SMS.

'''def main():
    e = Email('gustavo', 'ferreira', 'você ainda vai pagar por todas as escolhas que fez.')
    print(e.enviar())
    s = SMS('gustavo', 'sodré', 'a culpa é sua, e sempre será só sua. você tinha tudo na sua mão e você amassou igual papel.')
    print(s.enviar())

if __name__ == '__main__':
    main()'''

#Crie uma classe abstrata Conta com método abstrato aplicar_taxa(). Implemente ContaCorrente e ContaPremium.

'''def main():
    cc = ContaCorrente('gustavo', 5_000, 111)
    print(cc.aplicar_taxa())
    cp = ContaPremium('ferreira', 10_000, 222)
    print(cp.aplicar_taxa())

if __name__ == '__main__':
    main()'''

##Crie uma classe abstrata Dispositivo com método abstrato ligar(). Implemente TV e ArCondicionado.

'''def main():
    tv = TV('lg tv neo qled')
    print(tv.ligar())
    print(tv.ligar())
    ac = ArCondicionado('lg ar condicionado')
    print(ac.ligar())
    print(ac.ligar())

if __name__ == '__main__':
    main()'''

##10 médios
##Crie uma classe abstrata Autenticavel com método abstrato autenticar(senha). Em subclasses, armazene a senha em SHA-256 e compare o hash.

##Crie uma classe abstrata Relatorio com método abstrato gerar(). Implemente RelatorioPDF e RelatorioCSV.

##Crie uma classe abstrata ServicoStreaming com método abstrato calcular_mensalidade(). Implemente três planos.

##Crie uma classe abstrata Entrega com método abstrato prazo_estimado(). Implemente EntregaNormal, Expressa e Retirada.

##Crie uma classe abstrata Figura3D com métodos abstratos volume() e area_superficial(). Implemente Cubo e Cilindro.

##Crie uma classe abstrata Sensor com método abstrato ler_valor(). Implemente SensorTemperatura e SensorUmidade.

##Crie uma classe abstrata ProcessadorPagamento com métodos abstratos validar() e processar(). Implemente Pix e Cartao.

##Crie uma classe abstrata Exportador com método abstrato exportar(dados). Implemente ExportadorJSON e ExportadorTXT.

##Crie uma classe abstrata UsuarioBase com propriedade abstrata nivel_acesso e método abstrato descricao().

##Crie uma classe abstrata ArquivoSeguro com método abstrato salvar(). Em uma subclasse, antes de salvar, gere hash SHA-256 do conteúdo.

##10 difíceis
##Crie uma classe abstrata SistemaLogin com métodos abstratos cadastrar(), autenticar() e alterar_senha(), usando SHA-256 nas subclasses.

##Crie uma classe abstrata ContaInvestimento com métodos abstratos aplicar(), resgatar() e calcular_rendimento().

##Crie uma classe abstrata PersonagemBase com métodos abstratos atacar() e defender(), além de propriedade abstrata classe.

##Crie uma classe abstrata Repositorio com métodos salvar(), buscar() e listar(), implementando subclasses em memória e em arquivo texto.

#Crie uma classe abstrata ValidadorDocumento com método abstrato validar(). Implemente subclasses para CPF, e-mail e telefone.

#Crie uma classe abstrata CanalNotificacao com método abstrato enviar(mensagem) e propriedade abstrata destino.

#Crie uma classe abstrata Criptografador com método abstrato gerar_hash(texto). Implemente uma subclasse que use SHA-256 e outra que use outro algoritmo permitido pelo curso.

#Crie uma classe abstrata Imposto com método abstrato calcular(valor). Implemente subclasses para tipos distintos de produto.

#Crie uma classe abstrata ComponenteUI com método abstrato renderizar(). Implemente Botao, CampoTexto e CaixaSelecao.

#Crie uma classe abstrata Workflow com os passos abstratos iniciar(), executar() e finalizar(), e depois implemente dois fluxos concretos, como compra e suporte técnico.

#Encapsulamento
#10 fáceis
#Crie uma classe Pessoa com atributo privado __idade e métodos set_idade() e get_idade().

'''def main():
    p = Pessoa('gustavo', 28, 1.73)
    print(p.get_idade())
    print(p.__dict__)
    print(p.set_idade(29))
    print(p.__dict__)

if __name__ == '__main__':
    main()'''

#Crie uma classe Conta com atributo privado __saldo e método público ver_saldo().

'''def main():
    c = Conta('ferreira', 111, 10_000)
    print(c.ver_saldo())

if __name__ == '__main__':
    main()'''

#Crie uma classe Termometro com atributo privado __temperatura e métodos para aumentar e diminuir com validação.

'''def main():
    try:
        t = Termômetro()
        t.temperatura = 22
        print(t.temperatura)
    except:
        raise ValueError

if __name__ == '__main__':
    main()'''

#Crie uma classe Produto com atributo privado __preco e um @property para leitura.

'''def main():
    p = Produto(55.90)
    print(p.leitura)

if __name__ == '__main__':
    main()'''

#Crie uma classe Aluno com atributo privado __nota e @property com setter validando nota entre 0 e 10.

'''def main():
    try:
        a = Aluno(6.7)
        print(a.nota)
        a.nota = 7.9
        print(a.nota)
        a.nota = 11
        print(a.nota)
    except Exception as e:
        print(f'Houve um erro: {e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Luz com atributo privado __ligada e métodos ligar(), desligar() e estado.

'''def main():
    try:
        l = Luz()
        print(l.estado())
        print(l.ligar())
        print(l.ligar())
        print(l.desligar())
        print(l.desligar())
        print(l.estado())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Cronometro com atributo privado __segundos e método tic().

'''def main():
    try:
        c = Cronômetro()
        print(c.tic())
        print(c.tic())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Usuario com atributo privado __senha e método para verificar senha.

'''def main():
    try:
        u = Usuário()
        print(u.verificar_senha())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Bateria com atributo privado __nivel e métodos para carregar e descarregar sem passar de 0 e 100.

'''def main():
    try:
        b = Bateria()
        print(b.descarregar())
        print(b.carregar())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#Crie uma classe Estoque com atributo privado __quantidade e métodos para entrada e saída validadas.

'''def main():
    try:
        etq = Estoque()
        print(etq.qtd_estoque())
        print(etq.entrada(35))
        print(etq.saída(45))
        print(etq.qtd_estoque())
    except Exception as e:
        print(f'{e}')

if __name__ == '__main__':
    main()'''

#10 médios
#Crie uma classe ContaBancaria com __saldo, depositar(), sacar() e transferir(), impedindo acesso direto ao saldo.

#Crie uma classe Funcionario com atributo privado __salario e um @property com setter que impeça salário negativo.

#Crie uma classe Retangulo com atributos privados __largura e __altura, usando property para garantir valores positivos.

#Crie uma classe Pessoa com atributo privado __cpf e método público que retorne apenas os 3 últimos dígitos mascarados.

#Crie uma classe Postagem com atributo privado __curtidas, permitindo apenas incrementar por método público.

#Crie uma classe UsuarioSistema com atributo privado __senha_hash; o setter da senha deve receber texto puro e salvar SHA-256.

#Crie uma classe CartaoCredito com atributo privado __limite e método para compras que verifique saldo disponível.

#Crie uma classe Sensor com atributo privado __valor e leitura pública somente por propriedade.

#Crie uma classe Playlist com atributo privado __musicas e métodos controlados para adicionar, remover e listar.

#Crie uma classe ConfigApp com atributos privados e propriedades para impedir configurações inválidas.

#10 difíceis
#Crie uma classe SistemaLogin com __usuario, __senha_hash e __tentativas. Use property onde fizer sentido e bloqueie login após 3 erros.

#Crie uma classe ContaInvestimento com __saldo, __perfil_risco e __historico. Exponha o histórico sem permitir alteração externa direta.

#Crie uma classe Pedido com lista privada de itens e método total como propriedade somente leitura.

#Crie uma classe CofreDigital com conteúdo privado e senha armazenada como hash SHA-256. Só permita abrir com autenticação correta.

#Crie uma classe Aluno com notas privadas e média calculada por @property, sem permitir editar a média manualmente.

#Crie uma classe ServidorEmail com dados privados de configuração e propriedades para validar porta e host.

#Crie uma classe Contrato com atributo privado __valor e regras de reajuste permitidas apenas por método controlado.

#Crie uma classe Carrinho com lista privada de itens e propriedade quantidade_itens; o usuário não pode alterar a lista diretamente.

#Crie uma classe PessoaJuridica com atributo privado __cnpj e setter que normalize e valide tamanho.

#Crie uma classe ArquivoProtegido com atributo privado __checksum; sempre que o conteúdo mudar, recalcule SHA-256 automaticamente.

#Exercícios integrados
#10 médio-difíceis unindo herança, abstração e encapsulamento
#Crie um sistema de usuários com uma classe abstrata UsuarioBase, subclasses Cliente e Administrador, e encapsule a senha com hash SHA-256. Cada subclasse deve implementar descricao_permissoes().

#Crie um sistema bancário com classe abstrata Conta, subclasses ContaCorrente, ContaPoupanca e ContaPremium, com saldo encapsulado por property somente leitura e operações controladas por métodos.

#Crie um sistema de streaming com classe abstrata Plano, subclasses PlanoBasico, PlanoPadrao e PlanoPremium, e atributos encapsulados para mensalidade e limite de telas.

#Crie um sistema de entrega com classe abstrata Entrega, subclasses EntregaMotoboy, EntregaCorreios e RetiradaLoja, usando propriedades para controlar endereço e status.

#Crie um jogo com classe abstrata Personagem, subclasses Guerreiro, Mago e Arqueiro, com vida e mana encapsuladas e métodos abstratos de ataque especial.

#Crie um sistema de documentos com classe abstrata Documento, subclasses Contrato, Recibo e Relatorio, usando atributo privado para conteúdo e propriedade somente leitura para checksum SHA-256.

#Crie um sistema escolar com classe abstrata PessoaEscola, subclasses Aluno e Professor, encapsulando dados sensíveis e usando propriedades para acesso controlado.

#Crie um sistema de pagamentos com classe abstrata MetodoPagamento, subclasses Pix, CartaoCredito e Boleto, com validações encapsuladas e método abstrato processar().

#Crie um sistema de notificações com classe abstrata Canal, subclasses Email, SMS e Push, usando atributos privados para destino e mensagem, expostos por propriedades controladas.

#Crie um mini sistema de autenticação com classe abstrata Autenticavel, subclasses UsuarioComum e AdminMaster, senha encapsulada com SHA-256, contador privado de tentativas e método abstrato painel_inicial().