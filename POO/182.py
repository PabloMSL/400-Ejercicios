class Mozuca182_Contenedor:
    def _init_(self, Mozuca_inicial):
        self._Mozuca1_lista = list(Mozuca_inicial)

    def Mozuca_agregar(self, Mozuca2_item):
        """Delega el método 'append' a la lista interna."""
        self._Mozuca1_lista.append(Mozuca2_item)

    def Mozuca_tamano(self):
        return len(self._Mozuca1_lista)

# Objeto y Uso
Mozuca3_c = Mozuca182_Contenedor([1])
Mozuca3_c.Mozuca_agregar(2)
print(f"182. Delegación a lista interna: Tamaño={Mozuca3_c.Mozuca_tamano()}")