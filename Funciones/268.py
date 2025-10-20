def Mozuca268_concatenar_args(*Mozuca_textos):
    """Une todos los argumentos posicionales en una sola cadena."""
    return "".join(Mozuca_textos)

# Uso
Mozuca1_c = Mozuca268_concatenar_args("a", "b", "c")
print(f"268. Concatenar argumentos: {Mozuca1_c}")