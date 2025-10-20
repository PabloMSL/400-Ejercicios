class Mozuca127_Color:
    def _init_(self, Mozuca_hex):
        self.Mozuca_hex = Mozuca_hex

    def _repr_(self):
        # Devuelve una cadena que, idealmente, podría recrear el objeto
        return f"Mozuca127_Color('{self.Mozuca_hex}')"

# Objeto y Uso
Mozuca1_c = Mozuca127_Color("#FF0000")
print(f"127. _repr_: {repr(Mozuca1_c)}")
