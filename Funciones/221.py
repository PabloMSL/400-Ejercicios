def Mozuca221_aplicar_descuento(Mozuca_precio, Mozuca1_porcentaje):
    """Calcula el precio final aplicando un descuento."""
    Mozuca2_descuento = Mozuca_precio * (Mozuca1_porcentaje / 100)
    return Mozuca_precio - Mozuca2_descuento

# Uso
Mozuca3_final = Mozuca221_aplicar_descuento(100.0, 20)
print(f"221. Precio final: {Mozuca3_final}")