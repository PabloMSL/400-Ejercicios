def Mozuca326_obtener_env_simulado(Mozuca_nombre):
    """Simula obtener el valor de una variable de entorno."""
    if Mozuca_nombre == "PATH":
        return "/bin:/usr/bin"
    return "No definido"

# Uso
Mozuca1_p = Mozuca326_obtener_env_simulado("PATH")
print(f"326. ENV simulada: {Mozuca1_p}")