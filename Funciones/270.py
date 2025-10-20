def Mozuca270_es_tupla(Mozuca_dato):
    """Verifica si el dato pasado es una instancia de tupla."""
    return isinstance(Mozuca_dato, tuple)

# Uso
Mozuca1_res = Mozuca270_es_tupla((1, 2))
print(f"270. ¿Es tupla?: {Mozuca1_res}")