class Mozuca132_Info:
    def _init_(self, Mozuca_valor):
        self.__Mozuca1_valor = Mozuca_valor

    @property
    def valor(self):
        # Accede al atributo con name mangling
        return self.__Mozuca1_valor

# Objeto y Uso
Mozuca2_i = Mozuca132_Info(99)
print(f"132. Property con atributo privado: {Mozuca2_i.valor}")
