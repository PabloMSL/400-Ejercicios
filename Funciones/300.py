def Mozuca300_funcion_base(Mozuca_n1, Mozuca1_n2):
    return Mozuca_n1 * 2 + Mozuca1_n2

# Función principal
def Mozuca300_llamar_otra(Mozuca2_x, Mozuca3_y):
    """Llama a la función base y procesa el resultado."""
    Mozuca4_res_base = Mozuca300_funcion_base(Mozuca2_x, Mozuca3_y)
    return Mozuca4_res_base + 10

# Uso
Mozuca5_final = Mozuca300_llamar_otra(5, 3) # (5*2 + 3) + 10 = 23
print(f"300. Llamar a otra función: {Mozuca5_final}")