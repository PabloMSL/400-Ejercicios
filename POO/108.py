class Mozuca108_Util:
    @staticmethod
    def Mozuca_saludar():
        # No necesita 'self' ni 'cls'
        return "Hola desde una utilidad estática"

# Objeto y Uso
Mozuca1_s = Mozuca108_Util.Mozuca_saludar()
print(f"108. Método Estático: {Mozuca1_s}")
