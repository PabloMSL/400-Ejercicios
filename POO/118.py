class Mozuca118_Escalar:
    def _init_(self, Mozuca_valor):
        self.Mozuca_valor = Mozuca_valor

    def _mul_(self, other):
        # Multiplica el valor por un escalar (número)
        return self.Mozuca_valor * other

# Objeto y Uso
Mozuca1_e = Mozuca118_Escalar(8)
Mozuca2_res = Mozuca1_e * 5
print(f"118. Sobrecarga _mul_: {Mozuca2_res}")