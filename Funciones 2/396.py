def Mozuca396_interseccion_primero(Mozuca_lista1, Mozuca1_lista2):
    """Devuelve el primer elemento común a ambas listas, o None."""
    Mozuca2_conjunto1 = set(Mozuca_lista1)
    for Mozuca3_elem in Mozuca1_lista2:
        if Mozuca3_elem in Mozuca2_conjunto1:
            return Mozuca3_elem
    return None

# Uso
Mozuca4_inter = Mozuca396_interseccion_primero([1, 2, 3], [5, 3, 2])
print(f"396. Primer elemento común: {Mozuca4_inter}")