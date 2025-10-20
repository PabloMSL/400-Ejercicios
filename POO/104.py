class Mozuca104_Punto:
    def _init_(self, Mozuca_x, Mozuca1_y):
        self.Mozuca_x = Mozuca_x
        self.Mozuca1_y = Mozuca1_y

    def _str_(self):
        return f"Punto({self.Mozuca_x}, {self.Mozuca1_y})"

# Objeto y Uso
Mozuca2_pt = Mozuca104_Punto(5, 10)
print(f"104. _str_: {Mozuca2_pt}")