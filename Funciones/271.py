def Mozuca271_lanzar_moneda(Mozuca_eleccion):
    """Simula un lanzamiento y verifica si coincide con la elección (simulado)."""
    Mozuca1_resultado_simulado = "cara"
    return Mozuca_eleccion.lower() == Mozuca1_resultado_simulado

# Uso
Mozuca2_res = Mozuca271_lanzar_moneda("Cara")
print(f"271. Lanzamiento (simulado): {Mozuca2_res}")