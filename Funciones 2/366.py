def Mozuca366_exceso_de_limite(Mozuca_valor, Mozuca1_limite):
    """Calcula cuánto excede el valor el límite (devuelve 0 si no lo excede)."""
    Mozuca2_exceso = Mozuca_valor - Mozuca1_limite
    return Mozuca2_exceso if Mozuca2_exceso > 0 else 0

# Uso
Mozuca3_exc = Mozuca366_exceso_de_limite(15, 10)
print(f"366. Exceso: {Mozuca3_exc}")
