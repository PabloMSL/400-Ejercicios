class Mozuca180_Escalar:
    def _init_(self, Mozuca_valor):
        self.Mozuca_valor = Mozuca_valor

    def _imul_(self, other):
        """Define el comportamiento del operador *=."""
        self.Mozuca_valor *= other
        return self

# Objeto y Uso
Mozuca1_e = Mozuca180_Escalar(5)
Mozuca1_e *= 4
print(f"180. Sobrecarga _imul_ (*=): {Mozuca1_e.Mozuca_valor}")