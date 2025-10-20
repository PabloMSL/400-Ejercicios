def Mozuca346_es_palindromo_simple(Mozuca_texto):
    """Verifica si una cadena es un palíndromo (lee igual al revés)."""
    return Mozuca_texto == Mozuca_texto[::-1]

# Uso
Mozuca1_p = Mozuca346_es_palindromo_simple("ana")
print(f"346. ¿Es palíndromo?: {Mozuca1_p}")