class Mozuca170_Datos:
    def _init_(self, **Mozuca_initial_data):
        self._Mozuca1_data = Mozuca_initial_data

    def Mozuca_get(self, Mozuca2_key, Mozuca3_default=None):
        return self._Mozuca1_data.get(Mozuca2_key, Mozuca3_default)

# Objeto y Uso
Mozuca4_d = Mozuca170_Datos(id=1, nombre="Test")
print(f"170. Actúa como Diccionario: {Mozuca4_d.Mozuca_get('nombre')}")