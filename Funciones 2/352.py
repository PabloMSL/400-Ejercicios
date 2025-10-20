def Mozuca352_diferencia_conjuntos(Mozuca_c1, Mozuca1_c2):
    """Devuelve un conjunto con los elementos de C1 que no están en C2."""
    return Mozuca_c1.difference(Mozuca1_c2)

# Uso
Mozuca2_diff = Mozuca352_diferencia_conjuntos({1, 2, 3}, {3, 4})
print(f"352. Diferencia de conjuntos: {Mozuca2_diff}")
