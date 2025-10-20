class Mozuca187_Sensor:
    def Mozuca_leer(self): return 100

class Mozuca187_DispositivoBase:
    def Mozuca_encender(self): return "Encendido"

class Mozuca187_Termometro(Mozuca187_DispositivoBase): # Herencia
    def _init_(self):
        super()._init_()
        self.Mozuca_sensor = Mozuca187_Sensor() # Composición

    def Mozuca_medir(self):
        return self.Mozuca_encender() + f" | Lectura: {self.Mozuca_sensor.Mozuca_leer()}"

# Objeto y Uso
Mozuca1_t = Mozuca187_Termometro()
print(f"187. Herencia y Composición: {Mozuca1_t.Mozuca_medir()}")
