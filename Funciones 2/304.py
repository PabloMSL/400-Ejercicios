def Mozuca304_es_espacio_blanco(Mozuca_texto):
    """Devuelve True si la cadena está vacía o solo contiene espacios en blanco."""
    return Mozuca_texto.isspace()

# Uso
Mozuca1_e = Mozuca304_es_espacio_blanco("   ")
print(f"304. ¿Es solo espacios?: {Mozuca1_e}")