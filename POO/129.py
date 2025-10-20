class Mozuca129_Multiplicador:
    def _init_(self, Mozuca_factor):
        self.Mozuca_factor = Mozuca_factor

    def _call_(self, Mozuca1_n):
        # Permite llamar al objeto como una función
        return self.Mozuca_factor * Mozuca1_n

# Objeto y Uso
Mozuca2_m5 = Mozuca129_Multiplicador(5)
Mozuca3_res = Mozuca2_m5(10)
print(f"129. Objeto Invocable (_call_): {Mozuca3_res}")
