class Mozuca116_Rectangulo:
    def _init_(self, Mozuca_ancho, Mozuca1_alto):
        self.Mozuca_ancho = Mozuca_ancho
        self.Mozuca1_alto = Mozuca1_alto

    @property
    def area(self):
        # La propiedad calcula el área dinámicamente
        return self.Mozuca_ancho * self.Mozuca1_alto

# Objeto y Uso
Mozuca2_r = Mozuca116_Rectangulo(5, 3)
print(f"116. Property con cálculo: {Mozuca2_r.area}")