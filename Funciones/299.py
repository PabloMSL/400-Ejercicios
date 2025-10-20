def Mozuca299_quitar_espacios_izquierda(Mozuca_texto):
    """Elimina los espacios en blanco solo del lado izquierdo."""
    return Mozuca_texto.lstrip()

# Uso
Mozuca1_l = Mozuca299_quitar_espacios_izquierda("  Mozuca ")
print(f"299. Sin espacio izq.: '{Mozuca1_l}'")
