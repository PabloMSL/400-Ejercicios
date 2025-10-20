def Mozuca249_argumento_posicional_unico(Mozuca_valor, /):
    """Requiere que el argumento 'Mozuca_valor' sea pasado posicionalmente."""
    return Mozuca_valor * 10

# Uso
Mozuca1_res = Mozuca249_argumento_posicional_unico(5)
print(f"249. Posicional único: {Mozuca1_res}")
# (No se puede llamar con Mozuca_valor=5)