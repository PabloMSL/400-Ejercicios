def Mozuca284_eliminar_por_valor(Mozuca_lista, Mozuca1_valor):
    """Elimina la primera ocurrencia del valor de la lista (in-place)."""
    if Mozuca1_valor in Mozuca_lista:
        Mozuca_lista.remove(Mozuca1_valor)

# Uso
Mozuca2_l = [1, 2, 3]
Mozuca284_eliminar_por_valor(Mozuca2_l, 2)
print(f"284. Lista tras eliminar: {Mozuca2_l}")