def Mozuca377_consultar_db_simulado(Mozuca_query):
    """Simula una consulta a base de datos y devuelve un resultado (fijo)."""
    if "SELECT" in Mozuca_query.upper():
        return [{"id": 1, "nombre": "Resultado Fijo"}]
    return []

# Uso
Mozuca1_res = Mozuca377_consultar_db_simulado("SELECT * FROM users")
print(f"377. Consulta DB simulada: {Mozuca1_res}")