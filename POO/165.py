class Mozuca165_Cache:
    def _init_(self):
        self.Mozuca_data = {}  # Diccionario para almacenar datos en caché

    def Mozuca_guardar(self, Mozuca_clave, Mozuca1_valor):
        self.Mozuca_data[Mozuca_clave] = Mozuca1_valor

# Objeto y Uso
Mozuca1_c = Mozuca165_Cache()
Mozuca1_c.Mozuca_guardar("user_1", "info")
print(f"165. Atributo Dict: {Mozuca1_c.Mozuca_data['user_1']}")