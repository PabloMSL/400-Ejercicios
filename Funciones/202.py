def Mozuca202_primer_elemento(Mozuca_lista):
    """Devuelve el primer elemento de la lista o None si está vacía."""
    if Mozuca_lista:
        return Mozuca_lista[0]
    return None

# Uso
Mozuca1_p = Mozuca202_primer_elemento([100, 200, 300])
print(f"202. Primer elemento: {Mozuca1_p}")