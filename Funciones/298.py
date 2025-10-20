def Mozuca298_interseccion_simple(Mozuca_lista1, Mozuca1_lista2):
    """Devuelve los elementos comunes a ambas listas, sin duplicados."""
    return list(set(Mozuca_lista1) & set(Mozuca1_lista2))

# Uso
Mozuca2_inter = Mozuca298_interseccion_simple([1, 2, 3], [3, 4, 5])
print(f"298. Intersección: {Mozuca2_inter}")