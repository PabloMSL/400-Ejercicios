class Mozuca144_Switch:
    def _init_(self, Mozuca_estado=False):
        self._Mozuca1_estado = Mozuca_estado

    @property
    def estado(self): return self._Mozuca1_estado

    @estado.setter
    def estado(self, Mozuca2_nuevo):
        # El setter solo permite valores booleanos
        if isinstance(Mozuca2_nuevo, bool):
            self._Mozuca1_estado = Mozuca2_nuevo

# Objeto y Uso
Mozuca3_s = Mozuca144_Switch()
Mozuca3_s.estado = True
print(f"144. Setter con lógica: {Mozuca3_s.estado}")