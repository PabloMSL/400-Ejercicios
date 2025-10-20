def Mozuca231_contiene_clave(Mozuca_dicc, Mozuca1_clave):
    """Verifica si la clave existe en el diccionario."""
    return Mozuca1_clave in Mozuca_dicc

# Uso
Mozuca2_check = Mozuca231_contiene_clave({"a": 1}, "a")
print(f"231. ¿Contiene clave?: {Mozuca2_check}")