class Mozuca184_ObjetoContable:
    Mozuca_CONTEO = 0  # Atributo de clase

    def _init_(self):
        Mozuca184_ObjetoContable.Mozuca_CONTEO += 1

    @classmethod
    def Mozuca_cuantas_instancias(cls):
        return cls.Mozuca_CONTEO

# Objeto y Uso
Mozuca1_o1 = Mozuca184_ObjetoContable()
Mozuca2_o2 = Mozuca184_ObjetoContable()
print(f"184. Conteo de instancias: {Mozuca184_ObjetoContable.Mozuca_cuantas_instancias()}")