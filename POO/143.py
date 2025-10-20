class Mozuca143_Metadata:
    def _init_(self, **Mozuca_kwargs):
        # Almacena todos los argumentos de palabra clave
        self.Mozuca_propiedades = Mozuca_kwargs

    def Mozuca_get_prop(self, Mozuca1_key):
        return self.Mozuca_propiedades.get(Mozuca1_key, "N/A")

# Objeto y Uso
Mozuca2_m = Mozuca143_Metadata(autor="Yo", fecha="Hoy")
print(f"143. Constructor con **kwargs: {Mozuca2_m.Mozuca_get_prop('autor')}")