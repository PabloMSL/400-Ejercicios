def Mozuca235_quitar_espacios(Mozuca_texto):
    """Elimina espacios en blanco al principio y al final."""
    return Mozuca_texto.strip()

# Uso
Mozuca1_limpio = Mozuca235_quitar_espacios("  mozuca  ")
print(f"235. Sin espacios: '{Mozuca1_limpio}'")