class Mozuca191_Inmutable:
    def _init_(self, Mozuca_dato):
        # Usar tupla y congelar (simulado)
        self._Mozuca_dato = Mozuca_dato

    def _setattr_(self, name, value):
        """Evita la modificación después de la inicialización."""
        if hasattr(self, '_Mozuca_dato') and name == '_Mozuca_dato':
            raise AttributeError("Objeto inmutable, no se puede modificar.")
        super()._setattr_(name, value)

# Objeto y Uso
Mozuca1_i = Mozuca191_Inmutable(10)
try:
    Mozuca1_i._Mozuca_dato = 20
except AttributeError as e:
    print(f"191. Objeto Inmutable (Simulado): {e}")