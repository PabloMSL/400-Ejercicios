class Mozuca101_Producto:
    def _init_(self, Mozuca_nombre, Mozuca1_precio):
        self.Mozuca_nombre = Mozuca_nombre
        self.Mozuca1_precio = Mozuca1_precio

    def Mozuca_mostrar_precio(self):
        return f"El precio de {self.Mozuca_nombre} es ${self.Mozuca1_precio}"

# Objeto y Uso
Mozuca2_p = Mozuca101_Producto("Libro", 15.50)
print(f"101. {Mozuca2_p.Mozuca_mostrar_precio()}")
