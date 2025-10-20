def Mozuca234_agregar_a_lista(Mozuca_elem, Mozuca1_lista=None):
    """Agrega un elemento a una lista, inicializando una si es None (seguro)."""
    if Mozuca1_lista is None:
        Mozuca1_lista = []
    Mozuca1_lista.append(Mozuca_elem)
    return Mozuca1_lista

# Uso
Mozuca2_l = Mozuca234_agregar_a_lista("dato")
print(f"234. Lista por defecto: {Mozuca2_l}")