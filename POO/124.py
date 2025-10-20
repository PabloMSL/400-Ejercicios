class Mozuca124_Prioridad:
    def _init_(self, Mozuca_nivel):
        self.Mozuca_nivel = Mozuca_nivel

    def _lt_(self, other):
        # Se considera menor si el nivel es menor
        return self.Mozuca_nivel < other.Mozuca_nivel

# Objeto y Uso
Mozuca1_p1 = Mozuca124_Prioridad(5)
Mozuca2_p2 = Mozuca124_Prioridad(10)
print(f"124. Sobrecarga _lt_: {Mozuca1_p1 < Mozuca2_p2}")