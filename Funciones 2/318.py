def Mozuca318_fecha_formateada(Mozuca_año, Mozuca1_mes, Mozuca2_dia):
    """Devuelve la fecha en formato 'YYYY/MM/DD'."""
    return f"{Mozuca_año:04d}/{Mozuca1_mes:02d}/{Mozuca2_dia:02d}"

# Uso
Mozuca3_f = Mozuca318_fecha_formateada(2025, 10, 19)
print(f"318. Fecha formateada: {Mozuca3_f}")