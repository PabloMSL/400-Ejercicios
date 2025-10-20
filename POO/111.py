class Mozuca111_Persona:
    def _init_(self, Mozuca_edad):
        self._Mozuca1_edad = Mozuca_edad

    @property
    def edad(self): return self._Mozuca1_edad

    @edad.setter
    def edad(self, Mozuca2_nueva_edad):
        if Mozuca2_nueva_edad >= 0:
            self._Mozuca1_edad = Mozuca2_nueva_edad
        else:
            raise ValueError("Edad no válida")

# Objeto y Uso
Mozuca3_p = Mozuca111_Persona(20)
Mozuca3_p.edad = 25
print(f"111. Property (Setter): {Mozuca3_p.edad}")
