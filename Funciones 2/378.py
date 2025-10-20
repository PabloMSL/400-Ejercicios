def Mozuca378_es_palindromo_limpio(Mozuca_texto):
    """Verifica si es palíndromo, ignorando espacios y mayúsculas/minúsculas."""
    Mozuca1_limpio = "".join(Mozuca_texto.lower().split())
    return Mozuca1_limpio == Mozuca1_limpio[::-1]

# Uso
Mozuca2_p = Mozuca378_es_palindromo_limpio("Anita lava la tina")
print(f"378. ¿Es palíndromo limpio?: {Mozuca2_p}")