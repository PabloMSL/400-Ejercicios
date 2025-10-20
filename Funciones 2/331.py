def Mozuca331_crear_diccionario(Mozuca_claves, Mozuca1_valores):
    """Crea un diccionario uniendo las listas de claves y valores."""
    return dict(zip(Mozuca_claves, Mozuca1_valores))

# Uso
Mozuca2_d = Mozuca331_crear_diccionario(["id", "nombre"], [1, "M"])
print(f"331. Diccionario creado: {Mozuca2_d}")