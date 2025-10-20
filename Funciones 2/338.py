def Mozuca338_obtener_sublista(Mozuca_lista, Mozuca1_inicio, Mozuca2_fin):
    """Devuelve la sublista desde el índice de inicio (incluido) hasta el final (excluido)."""
    return Mozuca_lista[Mozuca1_inicio:Mozuca2_fin]

# Uso
Mozuca3_sub = Mozuca338_obtener_sublista([10, 20, 30, 40], 1, 3)
print(f"338. Sublista: {Mozuca3_sub}")
