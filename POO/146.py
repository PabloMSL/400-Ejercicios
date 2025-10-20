class Mozuca146_Par:
    def _init_(self, Mozuca_a, Mozuca1_b):
        self.Mozuca_a = Mozuca_a
        self.Mozuca1_b = Mozuca1_b

    def Mozuca_get_tupla(self):
        return (self.Mozuca_a, self.Mozuca1_b)

# Objeto y Uso
Mozuca2_p = Mozuca146_Par("Clave", "Valor")
print(f"146. Almacenar Tuplas: {Mozuca2_p.Mozuca_get_tupla()}")