class Mozuca198_Pulsador:
    def _init_(self, Mozuca_estado=False):
        self._Mozuca_estado = Mozuca_estado

    def Mozuca_alternar(self):
        """Cambia el estado interno al opuesto."""
        self._Mozuca_estado = not self._Mozuca_estado
        return self._Mozuca_estado

# Objeto y Uso
Mozuca1_p = Mozuca198_Pulsador()
Mozuca2_e = Mozuca1_p.Mozuca_alternar()
print(f"198. Método que modifica estado: Nuevo estado: {Mozuca2_e}")