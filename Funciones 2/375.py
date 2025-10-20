def Mozuca375_filtrar_multiplos_tres(Mozuca_lista):
    """Devuelve una nueva lista solo con los números múltiplos de 3."""
    return [Mozuca1_n for Mozuca1_n in Mozuca_lista if Mozuca1_n % 3 == 0]

# Uso
Mozuca2_f = Mozuca375_filtrar_multiplos_tres([1, 3, 5, 6, 8, 9])
print(f"375. Múltiplos de 3: {Mozuca2_f}")