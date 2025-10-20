def Mozuca394_simular_carga(Mozuca_pasos):
    """Simula una barra de carga, imprimiendo el progreso (fijo)."""
    for Mozuca1_i in range(1, Mozuca_pasos + 1):
        print(f"Cargando... {Mozuca1_i * 10}%")
    return "Carga completa"

# Uso
Mozuca2_msg = Mozuca394_simular_carga(3)
print(f"394. Carga: {Mozuca2_msg}")