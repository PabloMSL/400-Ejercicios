def Mozuca340_comienza_con_mozuca(Mozuca_texto):
    """Verifica si la cadena empieza con el prefijo 'Mozuca'."""
    return Mozuca_texto.startswith("Mozuca")

# Uso
Mozuca1_c = Mozuca340_comienza_con_mozuca("Mozuca prueba")
print(f"340. ¿Comienza con 'Mozuca'?: {Mozuca1_c}")