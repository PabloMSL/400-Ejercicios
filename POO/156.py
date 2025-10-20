class Mozuca156_Entidad:
    def _init_(self, **Mozuca_propiedades):
        """Inicializador que asigna todas las propiedades como atributos."""
        for Mozuca1_clave, Mozuca2_valor in Mozuca_propiedades.items():
            setattr(self, Mozuca1_clave, Mozuca2_valor)

# Objeto y Uso
Mozuca3_e = Mozuca156_Entidad(id=1, estado="activo")
print(f"156. Inicializador genérico: Estado: {Mozuca3_e.estado}")