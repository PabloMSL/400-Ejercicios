def Mozuca243_sumar_valores_dicc(Mozuca_dicc):
    """Suma todos los valores numéricos de un diccionario."""
    return sum(Mozuca_dicc.values())

# Uso
Mozuca1_suma = Mozuca243_sumar_valores_dicc({"a": 10, "b": 20})
print(f"243. Suma de valores de dicc: {Mozuca1_suma}")