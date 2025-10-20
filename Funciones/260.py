def Mozuca260_esta_en_rango(Mozuca_n, Mozuca1_min, Mozuca2_max):
    """Verifica si el número está incluido en el rango [min, max]."""
    return Mozuca1_min <= Mozuca_n <= Mozuca2_max

# Uso
Mozuca3_res = Mozuca260_esta_en_rango(5, 1, 10)
print(f"260. ¿Está en rango?: {Mozuca3_res}")
