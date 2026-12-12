#declaração de classe
class Gafanhoto:
    '''
    Testando a inserção de manual na classe Gafanhoto.
    '''
    def __init__(self, nome = '', idade = 0): #método construtor
        #atributos de instância
        self.nome = nome
        self.idade = idade
    #métodos de instância
    def aniversário(self):
        self.idade += 1

    def __str__(self):
        return f'{self.nome} é gafanhoto(a) e tem {self.idade} anos de idade.'
    
    def __getstate__(self):
        return f'Estado: nome: {self.nome}, idade: {self.idade}'
    

#declaração de objetos
g1 = Gafanhoto('Maria', 17)
g1.aniversário()
print(g1)
print(g1.__dict__)
print(g1.__getstate__())
print(g1.__class__)

g2 = Gafanhoto('Mauro', 53)
g2.aniversário()
print(g2)
print(g2.__dict__)
print(g2.__getstate__())

g3 = Gafanhoto()
print(g3)
print(g3.__dict__)
print(g3.__getstate__())

print(Gafanhoto.__doc__)