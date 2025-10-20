def Mozuca289_strs_a_ints(Mozuca_lista_strs):
    """Convierte una lista de strings numéricos a enteros."""
    return [int(Mozuca1_s) for Mozuca1_s in Mozuca_lista_strs]

# Uso
Mozuca2_nums = Mozuca289_strs_a_ints(["10", "20", "30"])
print(f"289. Strings a int: {Mozuca2_nums}")