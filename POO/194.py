class Mozuca194_NivelRegistro:
    Mozuca_DEBUG = 1
    Mozuca_INFO = 2
    Mozuca_ERROR = 3

    def Mozuca_get_nombre(self, Mozuca_n):
        if Mozuca_n == self.Mozuca_INFO: return "INFORMACION"
        return "OTRO"

# Objeto y Uso
Mozuca1_nr = Mozuca194_NivelRegistro()
print(f"194. Enumeración (Simulada): {Mozuca1_nr.Mozuca_get_nombre(Mozuca194_NivelRegistro.Mozuca_INFO)}")