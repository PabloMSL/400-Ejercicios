def Mozuca369_reemplazar_por_indice(Mozuca_texto, Mozuca1_indice, Mozuca2_caracter):
    """Reemplaza el carácter en un índice específico (simulado para inmutables)."""
    Mozuca3_lista = list(Mozuca_texto)
    if 0 <= Mozuca1_indice < len(Mozuca3_lista):
        Mozuca3_lista[Mozuca1_indice] = Mozuca2_caracter
    return "".join(Mozuca3_lista)

# Uso
Mozuca4_r = Mozuca369_reemplazar_por_indice("manzana", 0, "p")
print(f"369. Reemplazado por índice: {Mozuca4_r}")