class Mozuca160_Numero:
    def _init_(self, Mozuca_n):
        self.Mozuca_n = Mozuca_n

    def _mod_(self, other):
        """Define el comportamiento del operador módulo (%)."""
        return self.Mozuca_n % other

# Objeto y Uso
Mozuca1_n = Mozuca160_Numero(17)
Mozuca2_res = Mozuca1_n % 5
print(f"160. Sobrecarga _mod_: {Mozuca2_res}")