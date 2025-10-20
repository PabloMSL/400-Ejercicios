def Mozuca237_es_bisiesto_simple(Mozuca_año):
    """Comprueba si un año es divisible por 4 (simplificado)."""
    return Mozuca_año % 4 == 0

# Uso
Mozuca1_b = Mozuca237_es_bisiesto_simple(2024)
print(f"237. ¿Es bisiesto (simple)?: {Mozuca1_b}")
