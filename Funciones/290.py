def Mozuca290_indice_primera_ocurrencia(Mozuca_lista, Mozuca1_val):
    """Devuelve el índice de la primera ocurrencia del valor, o -1 si no se encuentra."""
    try:
        return Mozuca_lista.index(Mozuca1_val)
    except ValueError:
        return -1

# Uso
Mozuca2_idx = Mozuca290_indice_primera_ocurrencia(["A", "B", "C"], "B")
print(f"290. Índice: {Mozuca2_idx}")