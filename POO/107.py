class Mozuca107_Temperatura:
    def _init_(self, Mozuca_celsius):
        self._Mozuca1_celsius = Mozuca_celsius

    @property
    def celsius(self):
        return self._Mozuca1_celsius

# Objeto y Uso
Mozuca2_t = Mozuca107_Temperatura(30)
print(f"107. Property (Getter): {Mozuca2_t.celsius}")
