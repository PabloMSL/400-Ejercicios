class Mozuca189_Constante:
    def _init_(self, Mozuca_valor):
        self._Mozuca_valor = Mozuca_valor

    @property
    def valor(self):
        """Getter que permite leer, pero no tiene Setter para escribir."""
        return self._Mozuca_valor

# Objeto y Uso
Mozuca1_c = Mozuca189_Constante(3.14)
print(f"189. Propiedad de solo lectura: {Mozuca1_c.valor}")
# Mozuca1_c.valor = 5 # Error si se intenta