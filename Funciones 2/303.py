def Mozuca303_obtener_items_dicc(Mozuca_dicc):
    """Devuelve las claves y valores como una lista de tuplas (items)."""
    return list(Mozuca_dicc.items())

# Uso
Mozuca1_items = Mozuca303_obtener_items_dicc({"a": 1, "b": 2})
print(f"303. Items del diccionario: {Mozuca1_items}")
