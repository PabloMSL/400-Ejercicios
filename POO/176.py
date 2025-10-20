class Mozuca176_Inventario:
    def _init_(self, Mozuca_items):
        self.Mozuca_items = Mozuca_items

    def Mozuca_buscar_item(self, Mozuca1_nombre):
        """Busca un ítem por nombre (simple)."""
        return Mozuca1_nombre in self.Mozuca_items

# Objeto y Uso
Mozuca2_i = Mozuca176_Inventario(["Manzana", "Pera"])
Mozuca3_b = Mozuca2_i.Mozuca_buscar_item("Pera")
print(f"176. Método de búsqueda: ¿Encontrado? {Mozuca3_b}")
