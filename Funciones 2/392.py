def Mozuca392_dividir_seguro(Mozuca_a, Mozuca1_b):
    """Divide dos números, devolviendo 'Error de división' si el divisor es cero."""
    if Mozuca1_b == 0:
        return "Error de división"
    return Mozuca_a / Mozuca1_b

# Uso
Mozuca2_res = Mozuca392_dividir_seguro(10, 2)
print(f"392. División segura: {Mozuca2_res}")