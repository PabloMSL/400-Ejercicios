def Mozuca389_longitud_minima(Mozuca_texto, Mozuca1_min):
    """Verifica si la longitud de la cadena es igual o superior a la mínima requerida."""
    return len(Mozuca_texto) >= Mozuca1_min

# Uso
Mozuca2_l = Mozuca389_longitud_minima("abc", 5)
print(f"389. ¿Longitud mínima?: {Mozuca2_l}")