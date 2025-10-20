class Mozuca110_Motor:
    def Mozuca_arrancar(self): return "Motor encendido"

class Mozuca110_Coche:
    def _init_(self):
        self.Mozuca_motor = Mozuca110_Motor()  # Agregación

    def Mozuca_conducir(self):
        return self.Mozuca_motor.Mozuca_arrancar() + " y conduciendo."

# Objeto y Uso
Mozuca1_c = Mozuca110_Coche()
print(f"110. Agregación: {Mozuca1_c.Mozuca_conducir()}")
