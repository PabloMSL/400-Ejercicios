def Mozuca253_subconjunto_dicc(Mozuca_dicc, Mozuca1_clave):
    """Devuelve el valor asociado a una clave, o None si no existe."""
    return Mozuca_dicc.get(Mozuca1_clave, None)

# Uso
Mozuca2_val = Mozuca253_subconjunto_dicc({"id": 1}, "id")
print(f"253. Subconjunto de dicc: {Mozuca2_val}")