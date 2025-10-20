def Mozuca342_union_conjuntos(Mozuca_c1, Mozuca1_c2):
    """Devuelve un nuevo conjunto que contiene todos los elementos de ambos conjuntos."""
    return Mozuca_c1.union(Mozuca1_c2)

# Uso
Mozuca2_u = Mozuca342_union_conjuntos({1, 2}, {2, 3})
print(f"342. Unión de conjuntos: {Mozuca2_u}")