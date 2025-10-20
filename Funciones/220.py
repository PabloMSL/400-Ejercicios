def Mozuca220_contar_args(*Mozuca_args):
    """Usa *args para contar el número de argumentos posicionales pasados."""
    return len(Mozuca_args)

# Uso
Mozuca1_c = Mozuca220_contar_args(1, "dos", 3.0)
print(f"220. Conteo de argumentos: {Mozuca1_c}")