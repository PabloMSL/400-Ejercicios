class Mozuca183_ValidadorString:
    @classmethod
    def Mozuca_es_alfanumerico(cls, Mozuca_cadena):
        """Verifica si la cadena contiene solo caracteres alfanuméricos."""
        return str(Mozuca_cadena).isalnum()

# Objeto y Uso
Mozuca1_v = Mozuca183_ValidadorString.Mozuca_es_alfanumerico("abc123")
print(f"183. Método de Clase para validación: {Mozuca1_v}")