def Mozuca210_obtener_por_indice(Mozuca_lista, Mozuca1_idx):
    """Devuelve el elemento en el índice dado, si existe."""
    if 0 <= Mozuca1_idx < len(Mozuca_lista):
        return Mozuca_lista[Mozuca1_idx]
    return "Índice fuera de rango"

# Uso
Mozuca2_elem = Mozuca210_obtener_por_indice(["A", "B", "C"], 2)
print(f"210. Por índice: {Mozuca2_elem}")