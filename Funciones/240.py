def Mozuca240_multiplicar_lista_simple(Mozuca_nums):
    """Multiplica todos los elementos de una lista (simple)."""
    Mozuca1_res = 1
    for Mozuca2_n in Mozuca_nums:
        Mozuca1_res *= Mozuca2_n
    return Mozuca1_res

# Uso
Mozuca3_mult = Mozuca240_multiplicar_lista_simple([2, 3, 5])
print(f"240. Multiplicación de lista: {Mozuca3_mult}")
