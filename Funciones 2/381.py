def Mozuca381_lista_a_csv(Mozuca_lista):
    """Convierte una lista de strings a una cadena separada por comas."""
    return ", ".join(map(str, Mozuca_lista))

# Uso
Mozuca1_csv = Mozuca381_lista_a_csv(["a", 1, "c"])
print(f"381. Lista a CSV: {Mozuca1_csv}")
