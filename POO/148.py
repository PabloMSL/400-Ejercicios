class Mozuca148_Estado:
    def _init_(self):
        self.Mozuca_cambios = 0

    def Mozuca_cambiar(self, Mozuca1_nuevo):
        self.Mozuca_valor_actual = Mozuca1_nuevo # Creación dinámica
        self.Mozuca_cambios += 1

# Objeto y Uso
Mozuca1_e = Mozuca148_Estado()
Mozuca1_e.Mozuca_cambiar("Activo")
print(f"148. Atributo dinámico: {Mozuca1_e.Mozuca_valor_actual}")