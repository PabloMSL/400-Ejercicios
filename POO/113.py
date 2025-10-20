class Mozuca113_Configurador:
    def _init_(self):
        self.Mozuca_settings = {}

    def Mozuca_set_param(self, Mozuca1_key, Mozuca2_val):
        self.Mozuca_settings[Mozuca1_key] = Mozuca2_val
        return self  # Devuelve el propio objeto

# Objeto y Uso
Mozuca3_c = Mozuca113_Configurador()
Mozuca3_c.Mozuca_set_param("modo", "alto").Mozuca_set_param("nivel", 5)
print(f"113. Método Chainable: {Mozuca3_c.Mozuca_settings}")
