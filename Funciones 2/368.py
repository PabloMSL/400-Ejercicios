def Mozuca368_valor_predeterminado(Mozuca_tipo):
    """Devuelve el valor predeterminado (cero, cadena vacía, etc.) basado en un tipo (simulado)."""
    if Mozuca_tipo == "int":
        return 0
    elif Mozuca_tipo == "str":
        return ""
    return None

# Uso
Mozuca1_def = Mozuca368_valor_predeterminado("str")
print(f"368. Valor predeterminado: '{Mozuca1_def}'")