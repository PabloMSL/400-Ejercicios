def Mozuca362_acceso_seguro_lista(Mozuca_lista, Mozuca1_idx):
    """Devuelve el elemento en el índice, o 'Fuera de rango' si falla."""
    try:
        return Mozuca_lista[Mozuca1_idx]
    except IndexError:
        return "Fuera de rango"

# Uso
Mozuca2_res = Mozuca362_acceso_seguro_lista([10], 5)
print(f"362. Acceso seguro: {Mozuca2_res}")