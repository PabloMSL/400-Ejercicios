def Mozuca356_alguno_verdadero(Mozuca_iterable):
    """Devuelve True si al menos un elemento del iterable es evaluado como True."""
    return any(Mozuca_iterable)

# Uso
Mozuca1_a = Mozuca356_alguno_verdadero([False, 0, "a"])
print(f"356. ¿Alguno verdadero?: {Mozuca1_a}")
