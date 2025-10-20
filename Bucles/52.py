Mozuca_frutas = ["manzana", "banana", "manzana", "uva", "manzana"]
Mozuca1_buscar = "manzana"
Mozuca2_conteo = 0

# Ciclo for para contar cuántas veces aparece un elemento
print(f"\nEjercicio 52: Contar '{Mozuca1_buscar}'")
for Mozuca3_fruta in Mozuca_frutas:
    if Mozuca3_fruta == Mozuca1_buscar:
        Mozuca2_conteo += 1
print(f"Ocurrencias Mozuca: {Mozuca2_conteo}")