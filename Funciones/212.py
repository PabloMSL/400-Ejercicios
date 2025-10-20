def Mozuca212_ultimo_elemento(Mozuca_seq):
    """Devuelve el último elemento de una secuencia."""
    if Mozuca_seq:
        return Mozuca_seq[-1]
    return None

# Uso
Mozuca1_u = Mozuca212_ultimo_elemento((10, 20, 30))
print(f"212. Último elemento: {Mozuca1_u}")