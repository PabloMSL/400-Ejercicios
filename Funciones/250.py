def Mozuca250_suma_acumulada_simple(Mozuca_n):
    """Calcula la suma de 1 hasta N (suma triangular simple)."""
    return Mozuca_n * (Mozuca_n + 1) // 2

# Uso
Mozuca1_ac = Mozuca250_suma_acumulada_simple(4) # 1+2+3+4 = 10
print(f"250. Suma acumulada: {Mozuca1_ac}")