class Mozuca131_Filtro:
    def _init_(self, Mozuca_lista):
        self.Mozuca_lista = Mozuca_lista

    def Mozuca_filtrar_pares(self):
        return [Mozuca1_n for Mozuca1_n in self.Mozuca_lista if Mozuca1_n % 2 == 0]

# Objeto y Uso
Mozuca2_f = Mozuca131_Filtro([1, 2, 3, 4, 5])
print(f"131. Método con lista filtrada: {Mozuca2_f.Mozuca_filtrar_pares()}")