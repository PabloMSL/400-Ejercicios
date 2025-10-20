def Mozuca244_primera_letra(Mozuca_texto):
    """Devuelve el primer carácter de la cadena, si no está vacía."""
    if Mozuca_texto:
        return Mozuca_texto[0]
    return ""

# Uso
Mozuca1_pl = Mozuca244_primera_letra("Mozuca")
print(f"244. Primera letra: {Mozuca1_pl}")