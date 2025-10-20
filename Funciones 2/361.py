def Mozuca361_caracteres_unicos(Mozuca_texto):
    """Devuelve una lista de los caracteres únicos en la cadena, preservando el orden (simple)."""
    Mozuca1_lista = []
    for Mozuca2_c in Mozuca_texto:
        if Mozuca2_c not in Mozuca1_lista:
            Mozuca1_lista.append(Mozuca2_c)
    return Mozuca1_lista

# Uso
Mozuca3_unicos = Mozuca361_caracteres_unicos("aabbc")
print(f"361. Caracteres únicos: {Mozuca3_unicos}")