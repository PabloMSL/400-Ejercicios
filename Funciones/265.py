def Mozuca265_obtener_con_default(Mozuca_dicc, Mozuca1_clave, Mozuca2_default):
    """Obtiene el valor de la clave o devuelve un valor por defecto si no existe."""
    return Mozuca_dicc.get(Mozuca1_clave, Mozuca2_default)

# Uso
Mozuca3_def = Mozuca265_obtener_con_default({}, "x", 0)
print(f"265. Obtener con default: {Mozuca3_def}")