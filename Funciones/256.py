def Mozuca256_ultima_letra(Mozuca_texto):
    """Devuelve el último carácter de la cadena, si no está vacía."""
    if Mozuca_texto:
        return Mozuca_texto[-1]
    return ""

# Uso
Mozuca1_ul = Mozuca256_ultima_letra("Mozuca")
print(f"256. Última letra: {Mozuca1_ul}")