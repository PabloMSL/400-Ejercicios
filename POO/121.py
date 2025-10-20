class Mozuca121_Valor:
    def _init_(self, Mozuca_n):
        self._Mozuca1_n = Mozuca_n

    @property
    def numero(self): return self._Mozuca1_n

    @numero.setter
    def numero(self, Mozuca2_nuevo_n):
        if isinstance(Mozuca2_nuevo_n, (int, float)):
            self._Mozuca1_n = float(Mozuca2_nuevo_n)
        else:
            raise TypeError("Debe ser numérico")

# Objeto y Uso
Mozuca3_v = Mozuca121_Valor(5)
Mozuca3_v.numero = 7.5
print(f"121. Getter/Setter con validación: {Mozuca3_v.numero}")