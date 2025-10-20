def Mozuca327_contiene_solo_letras(Mozuca_texto):
    """Devuelve True si la cadena contiene solo caracteres alfabéticos."""
    return Mozuca_texto.isalpha()

# Uso
Mozuca1_l = Mozuca327_contiene_solo_letras("abc")
print(f"327. ¿Contiene solo letras?: {Mozuca1_l}")