class Mozuca120_Rueda:
    def Mozuca_rodar(self): return "Rueda rodando"

class Mozuca120_Bicicleta:
    def _init_(self):
        self.Mozuca_rueda_delantera = Mozuca120_Rueda()  # Composición

    def Mozuca_mover(self):
        return self.Mozuca_rueda_delantera.Mozuca_rodar()

# Objeto y Uso
Mozuca1_b = Mozuca120_Bicicleta()
print(f"120. Composición: {Mozuca1_b.Mozuca_mover()}")
