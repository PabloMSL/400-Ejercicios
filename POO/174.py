class Mozuca174_ValoresEstaticos:
    Mozuca_MAX_INT = 2147483647

    @staticmethod
    def Mozuca_get_max_int():
        """Devuelve una constante de clase sin necesidad de 'cls' o 'self'."""
        return Mozuca174_ValoresEstaticos.Mozuca_MAX_INT

# Objeto y Uso
Mozuca1_max = Mozuca174_ValoresEstaticos.Mozuca_get_max_int()
print(f"174. Estático devuelve constante: {Mozuca1_max}")