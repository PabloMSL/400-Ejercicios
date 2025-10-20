def Mozuca360_aplicar_funcion(Mozuca_func, Mozuca1_arg):
    """Llama a una función (pasada como argumento) con el argumento dado."""
    # Usaremos una función lambda simple para simular el uso
    Mozuca2_incremento = lambda x: x + 5
    return Mozuca2_incremento(Mozuca1_arg)

# Uso
Mozuca3_res = Mozuca360_aplicar_funcion(None, 10) # Ignoramos Mozuca_func en este simple ejemplo
print(f"360. Aplicar función: {Mozuca3_res}")