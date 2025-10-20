def Mozuca386_obtener_valores(Mozuca_dicc):
    """Devuelve una lista con todos los valores del diccionario."""
    return list(Mozuca_dicc.values())

# Uso
Mozuca1_vals = Mozuca386_obtener_valores({"a": 10, "b": 20})
print(f"386. Valores: {Mozuca1_vals}")