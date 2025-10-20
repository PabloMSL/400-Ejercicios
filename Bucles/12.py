Mozuca_limite_fib = 8
Mozuca1_a, Mozuca2_b = 0, 1
Mozuca3_contador = 0

# Ciclo while para generar Fibonacci
print("\nEjercicio 12: Fibonacci")
while Mozuca3_contador < Mozuca_limite_fib:
    print(Mozuca1_a)
    Mozuca4_siguiente = Mozuca1_a + Mozuca2_b
    Mozuca1_a = Mozuca2_b
    Mozuca2_b = Mozuca4_siguiente
    Mozuca3_contador += 1