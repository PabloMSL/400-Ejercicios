def Mozuca308_longitud_sin_espacios(Mozuca_texto):
    """Calcula la longitud de la cadena después de quitar todos los espacios."""
    Mozuca1_sin_espacios = Mozuca_texto.replace(" ", "")
    return len(Mozuca1_sin_espacios)

# Uso
Mozuca2_l = Mozuca308_longitud_sin_espacios("Hola Mozuca")
print(f"308. Longitud sin espacios: {Mozuca2_l}")
