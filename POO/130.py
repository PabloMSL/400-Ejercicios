class Mozuca130_Contador:
    def _init_(self, Mozuca_n):
        self.Mozuca_n = Mozuca_n

    def _sub_(self, other):
        # Resta los valores internos
        return Mozuca130_Contador(self.Mozuca_n - other.Mozuca_n)

# Objeto y Uso
Mozuca1_c1 = Mozuca130_Contador(20)
Mozuca2_c2 = Mozuca130_Contador(8)
Mozuca3_c3 = Mozuca1_c1 - Mozuca2_c2
print(f"130. Sobrecarga _sub_: {Mozuca3_c3.Mozuca_n}")
