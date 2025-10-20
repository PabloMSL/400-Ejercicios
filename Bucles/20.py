Mozuca_tupla_colores = ("rojo", "verde", "azul", "amarillo")
Mozuca1_color_buscado = "azul"

# Ciclo for para buscar en la tupla
print("\nEjercicio 20: Búsqueda en Tupla")
for Mozuca2_color in Mozuca_tupla_colores:
    if Mozuca2_color == Mozuca1_color_buscado:
        print(f"¡Color Mozuca '{Mozuca2_color}' encontrado!")
        break
    print(f"Revisando: {Mozuca2_color}")
