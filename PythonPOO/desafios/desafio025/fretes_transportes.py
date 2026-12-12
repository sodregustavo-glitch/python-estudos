from abc import ABC, abstractmethod


class Transporte(ABC):

    def __init__(self, distancia):
        self.ditancia = distancia
        self.frete = 0

    
    @abstractmethod
    def calcular_frete(self):
        pass


class Moto(Transporte):

    fator = 0.50

    def __init__(self, distancia):
        super().__init__(distancia)
        self.ditancia = distancia


    def calcular_frete(self):
        self.frete = self.ditancia * Moto.fator
        return f'Frete de Moto para uma distância de {self.ditancia}km custará: R${self.frete:,.2f}'


class Caminhao(Transporte):

    fator = 1.20

    def __init__(self, distancia):
        super().__init__(distancia)
        self.ditancia = distancia


    def calcular_frete(self):
        if self.ditancia < 50:
            return f'Entregas de caminhão apenas para distâncias acima de 50km.'
        else:
            self.frete = self.ditancia * Caminhao.fator
            return f'Frete de Caminhão para uma distância de {self.ditancia}km custará: R${self.frete:,.2f}'


class Drone(Transporte):

    fator = 9.50

    def __init__(self, distancia):
        super().__init__(distancia)
        self.ditancia = distancia


    def calcular_frete(self):
        if self.ditancia > 10:
            return f'Entregas de drone apenas para distâncias abaixo de 10km.'
        else:
            self.frete = self.ditancia * Drone.fator
            return f'Frete de Drone para uma distância de {self.ditancia}km custará: R${self.frete:,.2f}'