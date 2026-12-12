#mundo 4 orientação a objetos
#representar elementos do mundo real nos sistemas computacionais
#elementos - objetos
# C - Confiável - Isolamento entre as partes gera algo mais seguro. Ao alterar uma parte, nenhuma das outras é afetada. 
# O - Oportuno - Ao dividir tudo em partes, cada uma delas pode ser desenvolvida dem paralelo.
# M - Manutenível - Atualizar é mais fácil. Uma pequena alteração vai beneficiar todas as partes relacionadas.
# E - Extensível - Um sistema não deve ser estático. Tudo deve mudar e crescer para permanecer útil.
# R - Reutilizável - Objetos que foram criados para um sistema, pode ser aproveitados em outros sistemas.
# N - Natural - Mais fácil de entender. Maior atenção às funcionalidades do que aos detalhes de implementação.

# o que é um objeto? - Coisa material ou abstrata que é feita a partir de uma classe e pode ser descrita por meio de seus atributos,
# métodos e estado atual.

# o que é uma classe? - Formato a ser seguido sempre que eu quiser fazer objetos do mesmo tipo, com mesmas características, ou comportamentos.
# Nome da classe > Características (Atributos) > Funcionalidade (Métodos)

# quando acontece um instaciamento? - Seguir o padrão definido na classe para poder fazer o objeto.

# sabe definir o estado de um objeto? - Conjunto de valores de um objeto ao passar do tempo.


# Objetos são Variáveis evoluídas - além de guardar dados, podem executar funcionalidades.


'1. Quais são os pilares? Abstração, Encapsulamento, Herança, Polimorfismo.'
'2. O que é herança? É um relacionamento entre itens gerais (ancestrais) e tipos mais específicos (descendentes) desses itens, que herdam atributos e métodos dos níveis superiores. VANTAGENS: Reutilização de código, Organização hierárquica, Facilidade de manutenção, extensibilidade e Suporte a polimorfismo. -Herança: generalização/é uma relação do tipo "é um"-'
'3. O que é superclasse e subclasse? Superclasse: Classe mãe, Classe base, Ancestral. Subclasse: Classe filha, Classe derivada, Descendente.'
'4. O que é generealização e especialização? Generalização: classe com atributos genéricos, superclasse. Especialização: classe com atributos derivados, subclasses.'
'5. Como programar heranças de classes em python? ex004, ex005 e ex006'

'1. O que é abstração? É a prática de ignorar o irrelevante e focar estritamente no essencial! VANTAGENS: Maior legibilidade, Padronização, Simplificação e Segurança.'
'2. O que é uma classe pública?'
'3. O que é uma classe abstrata? Classe genérica que contém as características que as subclasses irão herdar.'
'4. O que um método concreto? Método desenvolvido na classe abstrata, mas que tem a mesma forma de exercutar para todas as subclasses. Diferente de método abstrato, que executa, mas não da mesma forma para todas as subclasses.'
'5. Você conhece as siglas ABC e DRY? ABC(Abstract Base Classes), DRY(Do not Repeat Yourself)'
'P.S.: Existe a abstração de dados, que acontece quando ignoramos informações desnecessárias para o escopo do projeto. E, existe a abstração de processos, quando não precisamos saber como um método faz seu trabalho, apenas saber que ele existe pela interface. Uma classe abstrata nunca será intanciada, já que ela será usada apenas como base para as subclasses. Ao definir um conjunto de métodos abstratos, dizemos que estamos criando a interface pública da classe. Uma classe abstrata pode ter métodos abstratos que deverão ser obrigatoriamente implementados nas subclasses. Mas, uma classe abstrata pode ter métodos concretos se els funcionarem da mesma maneira para todas as subclasses (DRY - Do not repeat yourself)'


'1. O que é wncapsulamento? Visa manter a integridade do sistema, protegendo o estado interno do objeto contra interfeências externas não regulamentadas.'
'2. Quais as vantagens de proteger objetos? Segurança e Controle, Facilidade de manutenção, Flexibilidade e Reutilização e Redução de efeitos colaterais.'
'3. É verdade que o python não protege nada? Tipos de Visibilidade: public (+) -> o escopo inteiro do programa tem acesso, protected (#) -> apenas as classes mãe e filhas tem acesso, private (-) -> apenas na classe mãe. MAS, O PYTHON NÃO CONSIDERA NADA DISSO!!!!! No entanto, o python trabalha com de outra maneira, o Consenting Adults - Liberdade com Responsabilidade.'
'P.S.: public (+): atrib1, protected(#): _atrib2, private(-): __atrib3'
'4. Como implementar visibilidade de atributos? com underline'
'5. O que é name mangling? Forma de identificar as proteções.'
'6. Como funciona o acesso a dados? criando validações de segurança'
'7. Como construir métodos acessores? Getters e Setters'
'8. Como usar o decorador @property?'
'9. Qual é a melhor técnica de acesso a dados em python?'