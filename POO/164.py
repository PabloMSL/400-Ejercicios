class Mozuca164_Formato:
    @staticmethod
    def Mozuca_formatear_fecha(Mozuca_dia, Mozuca1_mes):
        """Método estático para formatear una fecha simple."""
        return f"{Mozuca_dia:02d}/{Mozuca1_mes:02d}"

# Objeto y Uso
Mozuca1_f = Mozuca164_Formato.Mozuca_formatear_fecha(9, 11)
print(f"164. Método estático de formato: {Mozuca1_f}")