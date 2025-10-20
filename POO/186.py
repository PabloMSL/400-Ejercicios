class Mozuca186_Bloqueado:
    # Solo permite la creación de estos atributos
    _slots_ = ('Mozuca_x', 'Mozuca1_y')

    def _init_(self, Mozuca_x, Mozuca1_y):
        self.Mozuca_x = Mozuca_x
        self.Mozuca1_y = Mozuca1_y

# Objeto y Uso
Mozuca2_b = Mozuca186_Bloqueado(1, 2)
# Mozuca2_b.z = 3 # Esto fallaría (AttributeError) si no estuviera comentado
print(f"186. Uso de _slots_: {Mozuca2_b.Mozuca_x}")