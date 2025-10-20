def Mozuca314_segundo_elemento_tupla(Mozuca_tupla):
    """Devuelve el elemento en el índice 1 de la tupla (si existe)."""
    if len(Mozuca_tupla) > 1:
        return Mozuca_tupla[1]
    return None

# Uso
Mozuca1_s = Mozuca314_segundo_elemento_tupla((100, 200, 300))
print(f"314. Segundo elemento: {Mozuca1_s}")