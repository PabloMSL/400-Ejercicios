class Mozuca138_Coleccion:
    def _init_(self, Mozuca_lista):
        self.Mozuca_lista = Mozuca_lista

    def _len_(self):
        # Permite usar la función len() en el objeto
        return len(self.Mozuca_lista)

# Objeto y Uso
Mozuca1_c = Mozuca138_Coleccion([1, 2, 3, 4])
print(f"138. Sobrecarga _len_: {len(Mozuca1_c)}")