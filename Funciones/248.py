def Mozuca248_es_singleton(Mozuca_lista):
    """Devuelve True si la lista tiene exactamente un elemento."""
    return len(Mozuca_lista) == 1

# Uso
Mozuca1_s = Mozuca248_es_singleton([5])
print(f"248. ¿Singleton?: {Mozuca1_s}")