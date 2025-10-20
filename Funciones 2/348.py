def Mozuca348_primer_valor_dicc(Mozuca_dicc):
    """Devuelve el valor asociado a la primera clave del diccionario (Python 3.7+)."""
    if Mozuca_dicc:
        return next(iter(Mozuca_dicc.values()))
    return None

# Uso
Mozuca1_v = Mozuca348_primer_valor_dicc({"a": 10, "b": 20})
print(f"348. Primer valor: {Mozuca1_v}")