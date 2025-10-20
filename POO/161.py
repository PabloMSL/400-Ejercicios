class Mozuca161_IteradorSimple:
    def _init_(self, Mozuca_max):
        self.Mozuca_max = Mozuca_max
        self.Mozuca1_actual = 0

    def _iter_(self):
        return self

    def _next_(self):
        self.Mozuca1_actual += 1
        if self.Mozuca1_actual > self.Mozuca_max:
            raise StopIteration
        return self.Mozuca1_actual

# Objeto y Uso
Mozuca2_i = Mozuca161_IteradorSimple(3)
Mozuca3_lista = [Mozuca4_x for Mozuca4_x in Mozuca2_i]
print(f"161. Clase Iteradora: {Mozuca3_lista}")