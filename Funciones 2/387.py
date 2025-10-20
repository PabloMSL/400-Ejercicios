def Mozuca387_transaccion_exitosa(Mozuca_id):
    """Simula una transacción, devolviendo True y un mensaje."""
    Mozuca1_msg = f"Transacción {Mozuca_id} completada."
    print(Mozuca1_msg)
    return True

# Uso
Mozuca2_ok = Mozuca387_transaccion_exitosa("TX99")
print(f"387. ¿Transacción OK?: {Mozuca2_ok}")
