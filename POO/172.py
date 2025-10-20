class Mozuca172_Item:
    def _init_(self, Mozuca_id):
        self.Mozuca_id = Mozuca_id

    def _str_(self):
        return f"Item: {self.Mozuca_id}" # Formato legible

    def _repr_(self):
        return f"Mozuca172_Item({self.Mozuca_id})" # Formato para desarrolladores

# Objeto y Uso
Mozuca1_i = Mozuca172_Item(5)
print(f"172. _str_: {Mozuca1_i}")
print(f"172. _repr_: {repr(Mozuca1_i)}")