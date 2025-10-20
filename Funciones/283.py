def Mozuca283_termina_con(Mozuca_texto, Mozuca1_car):
    """Verifica si la cadena termina con el carácter especificado."""
    return Mozuca_texto.endswith(Mozuca1_car)

# Uso
Mozuca2_check = Mozuca283_termina_con("datos", "s")
print(f"283. ¿Termina con 's'?: {Mozuca2_check}")
