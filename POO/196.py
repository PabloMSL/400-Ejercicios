class Mozuca196_Ayuda:
    """
    Clase de ayuda para mostrar la documentación.
    Uso: Crear una instancia y llamar a Mozuca_ver_ayuda().
    """
    def Mozuca_ver_ayuda(self):
        """Muestra el Docstring de la clase."""
        return self._doc_.strip()

# Objeto y Uso
Mozuca1_a = Mozuca196_Ayuda()
print(f"196. Docstrings detallados: {Mozuca1_a.Mozuca_ver_ayuda().splitlines()[0]}")