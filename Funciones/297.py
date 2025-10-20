def Mozuca297_simular_retraso(Mozuca_iteraciones):
    """Usa un bucle simple para simular un retraso sin usar sleep."""
    Mozuca1_contador = 0
    for Mozuca2_i in range(Mozuca_iteraciones):
        Mozuca1_contador += Mozuca2_i
    return True

# Uso
Mozuca3_ok = Mozuca297_simular_retraso(100)
print(f"297. Retraso simulado: {Mozuca3_ok}")