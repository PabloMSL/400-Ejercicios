def Mozuca319_filtrar_mayor_que(Mozuca_lista, Mozuca1_limite):
    """Filtra y devuelve una nueva lista con números mayores al límite."""
    return [Mozuca2_n for Mozuca2_n in Mozuca_lista if Mozuca2_n > Mozuca1_limite]

# Uso
Mozuca3_f = Mozuca319_filtrar_mayor_que([1, 5, 10, 2], 4)
print(f"319. Lista filtrada: {Mozuca3_f}")