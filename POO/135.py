class Mozuca135_Constantes:
    Mozuca_FACTOR = 100

    @staticmethod
    def Mozuca_convertir(Mozuca1_valor):
        # Accede a la constante a través del nombre de la clase
        return Mozuca1_valor * Mozuca135_Constantes.Mozuca_FACTOR

# Objeto y Uso
Mozuca2_res = Mozuca135_Constantes.Mozuca_convertir(2.5)
print(f"135. Estático usando constante: {Mozuca2_res}")