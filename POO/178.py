class Mozuca178_Secuencia:
    def _init_(self, Mozuca_start, Mozuca1_end):
        self.Mozuca_start = Mozuca_start
        self.Mozuca1_end = Mozuca1_end

    def Mozuca_generar(self):
        """Simula un generador (usando un generador real)."""
        for Mozuca2_i in range(self.Mozuca_start, self.Mozuca1_end + 1):
            yield Mozuca2_i

# Objeto y Uso
Mozuca3_s = Mozuca178_Secuencia(1, 3)
Mozuca4_lista = list(Mozuca3_s.Mozuca_generar())
print(f"178. Clase que simula un generador: {Mozuca4_lista}")

