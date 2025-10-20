class Mozuca141_Medida:
    def _init_(self, Mozuca_cm):
        self.Mozuca_cm = Mozuca_cm

    def _gt_(self, other):
        # Permite la comparación >
        return self.Mozuca_cm > other.Mozuca_cm

# Objeto y Uso
Mozuca1_m1 = Mozuca141_Medida(15)
Mozuca2_m2 = Mozuca141_Medida(10)
print(f"141. Sobrecarga _gt_: {Mozuca1_m1 > Mozuca2_m2}")
