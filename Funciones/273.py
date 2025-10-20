def Mozuca273_sumar_par(Mozuca_a, Mozuca1_b):
    """Suma a y b solo si ambos son pares, sino devuelve 0."""
    if Mozuca_a % 2 == 0 and Mozuca1_b % 2 == 0:
        return Mozuca_a + Mozuca1_b
    return 0

# Uso
Mozuca2_suma = Mozuca273_sumar_par(4, 6)
print(f"273. Suma pares: {Mozuca2_suma}")
