def Mozuca247_reemplazar_caracter(Mozuca_texto, Mozuca1_viejo, Mozuca2_nuevo):
    """Reemplaza todas las ocurrencias de un carácter por otro."""
    return Mozuca_texto.replace(Mozuca1_viejo, Mozuca2_nuevo)

# Uso
Mozuca3_r = Mozuca247_reemplazar_caracter("casa", "a", "o")
print(f"247. Reemplazado: {Mozuca3_r}")