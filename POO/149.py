class Mozuca149_Totalizador:
    def _init_(self, Mozuca_total=0):
        self.Mozuca_total = Mozuca_total

    def _iadd_(self, other):
        # Permite el operador +=
        self.Mozuca_total += other
        return self

# Objeto y Uso
Mozuca1_t = Mozuca149_Totalizador(10)
Mozuca1_t += 5
print(f"149. Sobrecarga _iadd_ (+=): {Mozuca1_t.Mozuca_total}")