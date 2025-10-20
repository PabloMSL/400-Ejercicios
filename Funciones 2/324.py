def Mozuca324_es_digito(Mozuca_caracter):
    """Devuelve True si el carácter es un dígito decimal (0-9)."""
    return Mozuca_caracter.isdigit()

# Uso
Mozuca1_d = Mozuca324_es_digito("5")
print(f"324. ¿Es dígito?: {Mozuca1_d}")