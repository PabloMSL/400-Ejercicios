def Mozuca345_segundo_mas_grande(Mozuca_nums):
    """Encuentra el segundo número más grande en una lista única (asumiendo len >= 2)."""
    Mozuca1_ordenada = sorted(list(set(Mozuca_nums)), reverse=True)
    if len(Mozuca1_ordenada) >= 2:
        return Mozuca1_ordenada[1]
    return None

# Uso
Mozuca2_sg = Mozuca345_segundo_mas_grande([10, 5, 20, 15])
print(f"345. Segundo más grande: {Mozuca2_sg}")