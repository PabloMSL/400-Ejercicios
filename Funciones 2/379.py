def Mozuca379_ultima_clave_dicc(Mozuca_dicc):
    """Devuelve la última clave insertada en el diccionario (Python 3.7+)."""
    if Mozuca_dicc:
        return list(Mozuca_dicc.keys())[-1]
    return None

# Uso
Mozuca1_k = Mozuca379_ultima_clave_dicc({"a": 1, "b": 2})
print(f"379. Última clave: {Mozuca1_k}")