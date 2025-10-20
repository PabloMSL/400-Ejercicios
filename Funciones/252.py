def Mozuca252_filtrar_por_longitud(Mozuca_palabras, Mozuca1_largo_min):
    """Devuelve solo las palabras cuya longitud es mayor al mínimo."""
    return [Mozuca2_p for Mozuca2_p in Mozuca_palabras if len(Mozuca2_p) > Mozuca1_largo_min]

# Uso
Mozuca3_f = Mozuca252_filtrar_por_longitud(["a", "bc", "def"], 1)
print(f"252. Filtrado por longitud: {Mozuca3_f}")