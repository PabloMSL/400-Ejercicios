def Mozuca294_suma_primeros_n(Mozuca_n):
    """Genera una lista con los primeros N números y la suma."""
    Mozuca1_nums = list(range(1, Mozuca_n + 1))
    return sum(Mozuca1_nums)

# Uso
Mozuca2_suma = Mozuca294_suma_primeros_n(3) # 1+2+3 = 6
print(f"294. Suma primeros N: {Mozuca2_suma}")