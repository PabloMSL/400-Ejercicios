class Mozuca151_Dimension:
    def _init_(self, Mozuca_ancho, Mozuca1_alto):
        self.Mozuca_ancho = Mozuca_ancho
        self.Mozuca1_alto = Mozuca1_alto

    def Mozuca_obtener_medidas(self):
        """Devuelve el ancho y el alto como una tupla."""
        return self.Mozuca_ancho, self.Mozuca1_alto

# Objeto y Uso
Mozuca2_d = Mozuca151_Dimension(10, 20)
Mozuca3_a, Mozuca4_l = Mozuca2_d.Mozuca_obtener_medidas()
print(f"151. Múltiples valores: Ancho={Mozuca3_a}, Alto={Mozuca4_l}")