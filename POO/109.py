class Mozuca109_Vector:
    def _init_(self, Mozuca_x, Mozuca1_y):
        self.Mozuca_x = Mozuca_x
        self.Mozuca1_y = Mozuca1_y

    def _add_(self, other):
        # Suma componente a componente
        return Mozuca109_Vector(self.Mozuca_x + other.Mozuca_x, self.Mozuca1_y + other.Mozuca1_y)

# Objeto y Uso
Mozuca2_v1 = Mozuca109_Vector(1, 2)
Mozuca3_v2 = Mozuca109_Vector(3, 4)
Mozuca4_v3 = Mozuca2_v1 + Mozuca3_v2
print(f"109. Sobrecarga _add_: ({Mozuca4_v3.Mozuca_x}, {Mozuca4_v3.Mozuca1_y})")