Mozuca_config = {"url": "home.com", "port": 80, "timeout": 30}
Mozuca1_clave_buscada = "timeout"
Mozuca2_encontrado = False

# Ciclo for para buscar una clave en el diccionario
print(f"\nEjercicio 72: Buscar Clave '{Mozuca1_clave_buscada}'")
for Mozuca3_clave in Mozuca_config:
    if Mozuca3_clave == Mozuca1_clave_buscada:
        Mozuca2_encontrado = True
        break
if Mozuca2_encontrado:
    print("La clave Mozuca existe.")
