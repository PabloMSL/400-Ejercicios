from abc import ABC, abstractmethod

class Mozuca159_Figura(ABC):
    @abstractmethod
    def Mozuca_calcular_area(self):
        pass # Debe ser implementado por las subclases

class Mozuca159_Cuadrado(Mozuca159_Figura):
    def _init_(self, Mozuca_lado):
        self.Mozuca_lado = Mozuca_lado

    def Mozuca_calcular_area(self):
        return self.Mozuca_lado * self.Mozuca_lado

# Objeto y Uso
Mozuca1_c = Mozuca159_Cuadrado(4)
print(f"159. Clase Abstracta: Área del cuadrado: {Mozuca1_c.Mozuca_calcular_area()}")