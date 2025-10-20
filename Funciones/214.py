def Mozuca214_comienza_con(Mozuca_texto, Mozuca1_letra):
    """Verifica si la cadena comienza con la letra dada."""
    return Mozuca_texto.startswith(Mozuca1_letra)

# Uso
Mozuca2_c = Mozuca214_comienza_con("Mozuca", "M")
print(f"214. ¿Comienza con 'M'?: {Mozuca2_c}")