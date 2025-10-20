def Mozuca264_esta_ordenada(Mozuca_lista):
    """Verifica si la lista está ordenada de forma ascendente."""
    return Mozuca_lista == sorted(Mozuca_lista)

# Uso
Mozuca1_ord = Mozuca264_esta_ordenada([1, 5, 10])
print(f"264. ¿Está ordenada?: {Mozuca1_ord}")