def Mozuca225_ultimo_indice(Mozuca_lista):
    """Devuelve el índice del último elemento o -1 si está vacía."""
    if Mozuca_lista:
        return len(Mozuca_lista) - 1
    return -1

# Uso
Mozuca1_idx = Mozuca225_ultimo_indice([5, 10, 15])
print(f"225. Último índice: {Mozuca1_idx}")