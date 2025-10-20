def Mozuca307_generador_flotante(Mozuca_inicio, Mozuca1_paso):
    """Simula un generador devolviendo el siguiente número flotante."""
    return Mozuca_inicio + Mozuca1_paso

# Uso
Mozuca2_siguiente = Mozuca307_generador_flotante(1.0, 0.5)
print(f"307. Siguiente flotante: {Mozuca2_siguiente}")