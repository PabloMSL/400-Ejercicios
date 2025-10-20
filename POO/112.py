class Mozuca112_A:
    def Mozuca_metodo(self): return "A"
class Mozuca112_B(Mozuca112_A):
    def Mozuca_metodo(self): return super().Mozuca_metodo() + "B"
class Mozuca112_C(Mozuca112_B):
    def Mozuca_metodo(self): return super().Mozuca_metodo() + "C"

# Objeto y Uso
Mozuca1_c = Mozuca112_C()
print(f"112. Herencia Multinivel: {Mozuca1_c.Mozuca_metodo()}")