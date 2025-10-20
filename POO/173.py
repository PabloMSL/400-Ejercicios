class Mozuca173_Nivel:
    def _init_(self, Mozuca_puntos):
        self.Mozuca_puntos = Mozuca_puntos

    def _ge_(self, other):
        """Define el comportamiento del operador >=."""
        return self.Mozuca_puntos >= other.Mozuca_puntos

# Objeto y Uso
Mozuca1_n1 = Mozuca173_Nivel(100)
Mozuca2_n2 = Mozuca173_Nivel(90)
print(f"173. Sobrecarga _ge_: {Mozuca1_n1 >= Mozuca2_n2}")
