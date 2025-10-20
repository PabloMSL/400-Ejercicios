def Mozuca224_es_entero_positivo(Mozuca_n):
    """Verifica si el argumento es un entero mayor que cero."""
    return isinstance(Mozuca_n, int) and Mozuca_n > 0

# Uso
Mozuca1_res = Mozuca224_es_entero_positivo(5)
print(f"224. ¿Positivo?: {Mozuca1_res}")