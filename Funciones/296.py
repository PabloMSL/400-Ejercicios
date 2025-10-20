def Mozuca296_error_estandar(Mozuca_codigo):
    """Devuelve un mensaje de error basado en un código (simulado)."""
    if Mozuca_codigo == 404:
        return "Recurso no encontrado"
    return "Error desconocido"

# Uso
Mozuca1_err = Mozuca296_error_estandar(404)
print(f"296. Mensaje de error: {Mozuca1_err}")