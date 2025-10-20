def Mozuca358_son_disjuntos(Mozuca_c1, Mozuca1_c2):
    """Devuelve True si los dos conjuntos no tienen elementos en común."""
    return Mozuca_c1.isdisjoint(Mozuca1_c2)

# Uso
Mozuca2_d = Mozuca358_son_disjuntos({1, 2}, {3, 4})
print(f"358. ¿Son disjuntos?: {Mozuca2_d}")