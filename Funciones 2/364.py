def Mozuca364_clave_valor_coincide(Mozuca_dicc, Mozuca1_clave, Mozuca2_valor):
    """Verifica si la clave existe y su valor asociado es igual al valor esperado."""
    return Mozuca_dicc.get(Mozuca1_clave) == Mozuca2_valor

# Uso
Mozuca3_c = Mozuca364_clave_valor_coincide({"user": "admin"}, "user", "admin")
print(f"364. ¿Coincide clave/valor?: {Mozuca3_c}")