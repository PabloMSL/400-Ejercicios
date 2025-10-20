def Mozuca206_es_vocal(Mozuca_caracter):
    """Verifica si el caracter dado es una vocal (mayúscula o minúscula)."""
    Mozuca1_vocales = "aeiouAEIOU"
    return Mozuca_caracter in Mozuca1_vocales

# Uso
Mozuca2_check = Mozuca206_es_vocal('A')
print(f"206. ¿Es vocal?: {Mozuca2_check}")