def Mozuca288_claves_son_string(Mozuca_dicc):
    """Comprueba si todas las claves del diccionario son de tipo string."""
    for Mozuca1_k in Mozuca_dicc.keys():
        if not isinstance(Mozuca1_k, str):
            return False
    return True

# Uso
Mozuca2_check = Mozuca288_claves_son_string({"a": 1, "b": 2})
print(f"288. ¿Claves son string?: {Mozuca2_check}")