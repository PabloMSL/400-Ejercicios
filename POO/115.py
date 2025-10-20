class Mozuca115_Secreto:
    def _init_(self, Mozuca_dato):
        self.__Mozuca1_dato = Mozuca_dato  # Name Mangling

    def Mozuca_ver_dato(self):
        return self.__Mozuca1_dato

# Objeto y Uso
Mozuca2_s = Mozuca115_Secreto("oculto")
print(f"115. Atributo privado: {Mozuca2_s.Mozuca_ver_dato()}")
