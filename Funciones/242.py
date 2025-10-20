def Mozuca242_obtener_rango(Mozuca_inicio, Mozuca1_fin):
    """Devuelve una lista con números en el rango [inicio, fin)."""
    return list(range(Mozuca_inicio, Mozuca1_fin))

# Uso
Mozuca2_rango = Mozuca242_obtener_rango(5, 8)
print(f"242. Rango: {Mozuca2_rango}")