def Mozuca286_unir_con_separador(Mozuca_elementos, Mozuca1_sep):
    """Une los elementos de la lista en una sola cadena usando el separador."""
    return Mozuca1_sep.join(Mozuca_elementos)

# Uso
Mozuca2_unido = Mozuca286_unir_con_separador(["a", "b", "c"], "-")
print(f"286. Unido: {Mozuca2_unido}")