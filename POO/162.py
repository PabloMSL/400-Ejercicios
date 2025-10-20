class Mozuca162_Nombre:
    def _init_(self, Mozuca_nombre):
        self.nombre = Mozuca_nombre

    @property
    def nombre(self): return self._Mozuca1_nombre

    @nombre.setter
    def nombre(self, Mozuca2_nuevo_nombre):
        # Normaliza: Quita espacios y capitaliza
        self._Mozuca1_nombre = str(Mozuca2_nuevo_nombre).strip().capitalize()

# Objeto y Uso
Mozuca3_n = Mozuca162_Nombre("  juan ")
print(f"162. Setter con normalización: {Mozuca3_n.nombre}")
