class Mozuca145_Registro:
    def _init_(self, Mozuca_ids):
        self.Mozuca_ids = set(Mozuca_ids)

    def _contains_(self, Mozuca1_item):
        # Permite usar el operador 'in'
        return Mozuca1_item in self.Mozuca_ids

# Objeto y Uso
Mozuca2_r = Mozuca145_Registro([10, 20, 30])
print(f"145. Sobrecarga _contains_: {20 in Mozuca2_r}")