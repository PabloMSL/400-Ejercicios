def Mozuca272_obtener_claves(Mozuca_dicc):
    """Devuelve una lista con todas las claves del diccionario."""
    return list(Mozuca_dicc.keys())

# Uso
Mozuca1_claves = Mozuca272_obtener_claves({"x": 1, "y": 2})
print(f"272. Claves: {Mozuca1_claves}")