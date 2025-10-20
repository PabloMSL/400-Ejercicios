class Mozuca166_Potencia:
    def _init_(self, Mozuca_base):
        self.Mozuca_base = Mozuca_base

    def _pow_(self, other):
        """Define el comportamiento del operador de potencia (**)."""
        return self.Mozuca_base ** other

# Objeto y Uso
Mozuca1_p = Mozuca166_Potencia(2)
Mozuca2_res = Mozuca1_p ** 5
print(f"166. Sobrecarga _pow_: {Mozuca2_res}")