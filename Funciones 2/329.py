def Mozuca329_lista_inversa(Mozuca_original):
    """Devuelve una nueva lista con los elementos en orden inverso."""
    Mozuca1_copia = Mozuca_original[:]
    Mozuca1_copia.reverse()
    return Mozuca1_copia

# Uso
Mozuca2_inv = Mozuca329_lista_inversa([1, 2, 3])
print(f"329. Lista inversa: {Mozuca2_inv}")
