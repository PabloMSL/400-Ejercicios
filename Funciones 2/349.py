def Mozuca349_quitar_espacios_derecha(Mozuca_texto):
    """Elimina los espacios en blanco solo del lado derecho (final)."""
    return Mozuca_texto.rstrip()

# Uso
Mozuca1_r = Mozuca349_quitar_espacios_derecha(" Mozuca  ")
print(f"349. Sin espacio der.: '{Mozuca1_r}'")