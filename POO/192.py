class Mozuca192_Calculadora:
    def __Mozuca_validar(self, Mozuca_n):
        """Método 'privado' para validación."""
        if not isinstance(Mozuca_n, (int, float)):
            raise TypeError("Debe ser un número")

    def Mozuca_duplicar(self, Mozuca_n):
        self.__Mozuca_validar(Mozuca_n)
        return Mozuca_n * 2

# Objeto y Uso
Mozuca1_c = Mozuca192_Calculadora()
print(f"192. Método de ayuda 'privado': {Mozuca1_c.Mozuca_duplicar(12)}")