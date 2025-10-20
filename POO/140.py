class Mozuca140_Codigo:
    Mozuca_MAPEO = {1: "Error", 2: "Advertencia", 0: "OK"}

    def _init_(self, Mozuca_codigo):
        self.Mozuca_codigo = Mozuca_codigo

    def Mozuca_get_estado(self):
        return Mozuca140_Codigo.Mozuca_MAPEO.get(self.Mozuca_codigo, "Desconocido")

# Objeto y Uso
Mozuca1_c = Mozuca140_Codigo(2)
print(f"140. Atributo de Clase (Mapeo): {Mozuca1_c.Mozuca_get_estado()}")