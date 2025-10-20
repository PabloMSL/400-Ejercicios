def Mozuca367_contar_mayor_que(Mozuca_lista, Mozuca1_valor):
    """Cuenta cuántos elementos en la lista son mayores que el valor dado."""
    Mozuca2_conteo = 0
    for Mozuca3_n in Mozuca_lista:
        if Mozuca3_n > Mozuca1_valor:
            Mozuca2_conteo += 1
    return Mozuca2_conteo

# Uso
Mozuca4_c = Mozuca367_contar_mayor_que([1, 5, 10, 2], 4)
print(f"367. Conteo mayores que: {Mozuca4_c}")