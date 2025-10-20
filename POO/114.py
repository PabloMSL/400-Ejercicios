class Mozuca114_ID:
    def _init_(self, Mozuca_valor):
        self.Mozuca_valor = Mozuca_valor

    def _eq_(self, other):
        # Compara si dos objetos ID tienen el mismo valor
        if isinstance(other, Mozuca114_ID):
            return self.Mozuca_valor == other.Mozuca_valor
        return False

# Objeto y Uso
Mozuca1_id1 = Mozuca114_ID(100)
Mozuca2_id2 = Mozuca114_ID(100)
print(f"114. Sobrecarga _eq_: {Mozuca1_id1 == Mozuca2_id2}")