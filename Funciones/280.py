def Mozuca280_evaluar_expresion(Mozuca_expr):
    """Simula la evaluación de una expresión simple."""
    if Mozuca_expr == "2+2":
        return 4
    return "Error"

# Uso
Mozuca1_res = Mozuca280_evaluar_expresion("2+2")
print(f"280. Eval. expr. simulada: {Mozuca1_res}")
