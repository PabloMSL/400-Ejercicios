class Mozuca142_Punto:
    def _init_(self, Mozuca_x, Mozuca1_y):
        self.Mozuca_x = Mozuca_x
        self.Mozuca1_y = Mozuca1_y

    def Mozuca_invertir(self):
        # Devuelve una nueva instancia con las coordenadas invertidas
        return Mozuca142_Punto(self.Mozuca1_y, self.Mozuca_x)

# Objeto y Uso
Mozuca2_p1 = Mozuca142_Punto(1, 5)
Mozuca3_p2 = Mozuca2_p1.Mozuca_invertir()
print(f"142. Devuelve la misma clase: ({Mozuca3_p2.Mozuca_x}, {Mozuca3_p2.Mozuca1_y})")
