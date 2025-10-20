def Mozuca276_procesar_kwargs(**Mozuca_kwargs):
    """Cuenta el número de argumentos de palabra clave recibidos."""
    return len(Mozuca_kwargs)

# Uso
Mozuca1_c = Mozuca276_procesar_kwargs(a=1, b=2, c=3)
print(f"276. Conteo kwargs: {Mozuca1_c}")