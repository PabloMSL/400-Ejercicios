def Mozuca337_es_solo_blanco(Mozuca_texto):
    """Devuelve True si la cadena está vacía o solo contiene espacios al quitar whitespaces."""
    return not bool(Mozuca_texto.strip())

# Uso
Mozuca1_b = Mozuca337_es_solo_blanco(" \t ")
print(f"337. ¿Es solo blanco?: {Mozuca1_b}")