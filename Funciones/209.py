def Mozuca209_grados_a_radianes(Mozuca_grados):
    """Simula la conversión de grados a radianes (multiplica por PI/180)."""
    Mozuca1_factor = 0.01745 # Aproximación de PI/180
    return Mozuca_grados * Mozuca1_factor

# Uso
Mozuca2_rad = Mozuca209_grados_a_radianes(180)
print(f"209. Radianes (aprox.): {Mozuca2_rad:.3f}"