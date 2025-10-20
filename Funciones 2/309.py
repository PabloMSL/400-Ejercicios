def Mozuca309_todos_verdaderos(Mozuca_iterable):
    """Devuelve True si todos los elementos del iterable son evaluados como True."""
    return all(Mozuca_iterable)

# Uso
Mozuca1_t = Mozuca309_todos_verdaderos([True, 1, "a"])
print(f"309. ¿Todos verdaderos?: {Mozuca1_t}")