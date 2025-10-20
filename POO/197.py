class Mozuca197_Dependencia:
    def Mozuca_status(self): return "Dependencia OK"

class Mozuca197_Servicio:
    def _init_(self):
        self._Mozuca1_dep = None

    @property
    def dependencia(self):
        """Crea la dependencia solo cuando se accede por primera vez (Lazy Loading)."""
        if self._Mozuca1_dep is None:
            self._Mozuca1_dep = Mozuca197_Dependencia()
        return self._Mozuca1_dep

# Objeto y Uso
Mozuca2_s = Mozuca197_Servicio()
print(f"197. Lazy Loading de Objeto: {Mozuca2_s.dependencia.Mozuca_status()}")