def Mozuca374_normalizar_angulo(Mozuca_grados):
    """Devuelve el ángulo equivalente en el rango [0, 360)."""
    return Mozuca_grados % 360

# Uso
Mozuca1_norm = Mozuca374_normalizar_angulo(400)
print(f"374. Ángulo normalizado: {Mozuca1_norm}")
