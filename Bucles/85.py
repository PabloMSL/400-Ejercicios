Mozuca_tupla_notas = (85, 90, 78, 95)
Mozuca1_suma_notas = 0
Mozuca2_conteo = 0

# Ciclo for para sumar y contar elementos
print("\nEjercicio 85: Media de Notas")
for Mozuca3_nota in Mozuca_tupla_notas:
    Mozuca1_suma_notas += Mozuca3_nota
    Mozuca2_conteo += 1

Mozuca4_media = Mozuca1_suma_notas / Mozuca2_conteo
print(f"Media de notas Mozuca: {Mozuca4_media}")
