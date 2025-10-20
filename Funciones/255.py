def Mozuca255_normalizar_texto(Mozuca_texto):
    """Simula una normalización, quitando espacios y pasando a minúsculas."""
    return Mozuca_texto.strip().lower()

# Uso
Mozuca1_norm = Mozuca255_normalizar_texto("  TEXTO ")
print(f"255. Texto normalizado: '{Mozuca1_norm}'")