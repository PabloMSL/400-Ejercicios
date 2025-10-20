def Mozuca344_crear_encabezado(Mozuca_titulo):
    """Devuelve el título rodeado de líneas de asteriscos."""
    Mozuca1_linea = "*" * (len(Mozuca_titulo) + 4)
    return f"{Mozuca1_linea}\n* {Mozuca_titulo} *\n{Mozuca1_linea}"

# Uso
Mozuca2_h = Mozuca344_crear_encabezado("Ejemplo")
print(f"344. Encabezado:\n{Mozuca2_h}")