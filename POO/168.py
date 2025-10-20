class Mozuca168_Izquierda:
    def Mozuca_metodo(self): return "Izquierda"
class Mozuca168_Derecha:
    def Mozuca_metodo(self): return "Derecha"

class Mozuca168_Ambos(Mozuca168_Izquierda, Mozuca168_Derecha):
    # Hereda de Izquierda primero
    pass

# Objeto y Uso
Mozuca1_a = Mozuca168_Ambos()
print(f"168. Herencia Múltiple (MRO): {Mozuca1_a.Mozuca_metodo()}")