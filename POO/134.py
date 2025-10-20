class Mozuca134_Dataset:
    def _init_(self, Mozuca_data):
        self.Mozuca_data = Mozuca_data

    def _getitem_(self, Mozuca1_key):
        # Permite usar el operador []
        return self.Mozuca_data[Mozuca1_key]

# Objeto y Uso
Mozuca2_d = Mozuca134_Dataset({"A": 10, "B": 20})
print(f"134. Sobrecarga _getitem_: {Mozuca2_d['B']}")