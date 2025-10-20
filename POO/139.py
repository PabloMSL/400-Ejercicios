class Mozuca139_Validador:
    def Mozuca_validar(self, Mozuca_dato):
        if not isinstance(Mozuca_dato, str):
            raise TypeError("El dato debe ser una cadena.")
        return True

# Objeto y Uso
Mozuca1_v = Mozuca139_Validador()
try:
    Mozuca1_v.Mozuca_validar(123)
except TypeError as e:
    print(f"139. Método que lanza excepción: {e}")