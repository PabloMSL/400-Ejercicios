def Mozuca370_crear_archivo_simulado(Mozuca_nombre, Mozuca1_contenido):
    """Simula la acción de crear un archivo y escribir contenido, devolviendo un estado."""
    Mozuca2_long = len(Mozuca1_contenido)
    return f"Archivo '{Mozuca_nombre}' creado con {Mozuca2_long} caracteres."

# Uso
Mozuca3_msg = Mozuca370_crear_archivo_simulado("log.txt", "Inicio.")
print(f"370. Archivo simulado: {Mozuca3_msg}")