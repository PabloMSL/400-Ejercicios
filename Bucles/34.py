Mozuca_inicio = 65  # Código ASCII para 'A'
Mozuca1_fin = 70    # Código ASCII para 'F'

# Ciclo for para imprimir los caracteres de un rango ASCII
print("\nEjercicio 34: Caracteres ASCII (A-F)")
for Mozuca2_codigo in range(Mozuca_inicio, Mozuca1_fin + 1):
    Mozuca3_caracter = chr(Mozuca2_codigo)
    print(f"Código {Mozuca2_codigo}: {Mozuca3_caracter}")