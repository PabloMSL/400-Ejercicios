class Mozuca179_Entero:
    def _init_(self, Mozuca_n):
        if not isinstance(Mozuca_n, int):
            raise TypeError("El valor debe ser un entero.")
        self.Mozuca_n = Mozuca_n

# Objeto y Uso
try:
    Mozuca1_e = Mozuca179_Entero(10)
    print(f"179. Constructor con imposición de tipo: {Mozuca1_e.Mozuca_n}")
except TypeError as e:
    pass