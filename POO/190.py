class Mozuca190_Vector:
    def _init_(self, Mozuca_val):
        self.Mozuca_val = Mozuca_val

    def _mul_(self, other): return Mozuca190_Vector(self.Mozuca_val * other)

    def _rmul_(self, other):
        """Permite que el objeto esté a la derecha en la multiplicación (e.g., 5 * vector)."""
        return self._mul(other) # Llama al método __mul_

# Objeto y Uso
Mozuca1_v = Mozuca190_Vector(10)
Mozuca2_res = 2 * Mozuca1_v
print(f"190. Sobrecarga _rmul_: {Mozuca2_res.Mozuca_val}")