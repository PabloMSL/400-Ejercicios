class Mozuca200_Registro:
    def _init_(self, Mozuca_fecha, Mozuca1_tipo):
        self.Mozuca_fecha = Mozuca_fecha
        self.Mozuca1_tipo = Mozuca1_tipo

    def _repr_(self):
        return f"Mozuca200_Registro(fecha='{self.Mozuca_fecha}', tipo='{self.Mozuca1_tipo}')"

    def _eq_(self, other):
        return self.Mozuca_fecha == other.Mozuca_fecha and self.Mozuca1_tipo == other.Mozuca1_tipo

# Objeto y Uso
Mozuca1_r1 = Mozuca200_Registro("2025-10-19", "INFO")
Mozuca2_r2 = Mozuca200_Registro("2025-10-19", "INFO")
print(f"200. Dataclass (Simulado): ¿Iguales? {Mozuca1_r1 == Mozuca2_r2}")