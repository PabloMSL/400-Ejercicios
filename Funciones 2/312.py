def Mozuca312_unir_con_salto(Mozuca_lista_strs):
    """Une una lista de cadenas con un salto de línea ('\n') como separador."""
    return "\n".join(Mozuca_lista_strs)

# Uso
Mozuca1_u = Mozuca312_unir_con_salto(["Línea1", "Línea2"])
print(f"312. Unido con salto:\n{Mozuca1_u}")
