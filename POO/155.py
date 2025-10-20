class Mozuca155_Fraccion:
    def _init_(self, Mozuca_n):
        self.Mozuca_n = Mozuca_n

    def _truediv_(self, other):
        """Define el comportamiento de la división (/), devolviendo el resultado."""
        return self.Mozuca_n / other.Mozuca_n

# Objeto y Uso
Mozuca1_f1 = Mozuca155_Fraccion(10)
Mozuca2_f2 = Mozuca155_Fraccion(4)
Mozuca3_res = Mozuca1_f1 / Mozuca2_f2
print(f"155. Sobrecarga _truediv_: {Mozuca3_res}")