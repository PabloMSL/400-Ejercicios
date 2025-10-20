class Mozuca125_ListaDinamica:
    def _init_(self, *Mozuca_elementos):
        # Almacena los argumentos posicionales en una lista
        self.Mozuca_data = list(Mozuca_elementos)

    def Mozuca_contar(self):
        return len(self.Mozuca_data)

# Objeto y Uso
Mozuca1_ld = Mozuca125_ListaDinamica(1, "a", True)
print(f"125. Constructor con *args: {Mozuca1_ld.Mozuca_contar()} elementos")