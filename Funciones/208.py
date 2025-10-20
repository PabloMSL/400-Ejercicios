def Mozuca208_info_producto(*, Mozuca_id, Mozuca1_precio):
    """Devuelve una cadena de información, requiriendo argumentos de palabra clave."""
    return f"ID: {Mozuca_id}, Precio: ${Mozuca1_precio}"

# Uso
Mozuca2_info = Mozuca208_info_producto(Mozuca_id=7, Mozuca1_precio=99.99)
print(f"208. Keyword Args: {Mozuca2_info}")