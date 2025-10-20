def Mozuca293_es_alfa_numerico(Mozuca_texto):
    """Verifica si la cadena contiene solo caracteres alfanuméricos (a-z, 0-9)."""
    return Mozuca_texto.isalnum()

# Uso
Mozuca1_an = Mozuca293_es_alfa_numerico("Data123")
print(f"293. ¿Es alfanumérico?: {Mozuca1_an}")