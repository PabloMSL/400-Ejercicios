def Mozuca320_tiene_duplicados(Mozuca_lista):
    """Devuelve True si la lista tiene elementos duplicados."""
    return len(Mozuca_lista) != len(set(Mozuca_lista))

# Uso
Mozuca1_d = Mozuca320_tiene_duplicados([1, 2, 2])
print(f"320. ¿Tiene duplicados?: {Mozuca1_d}")