class Mozuca119_Coordenada:
    def _init_(self, Mozuca_x, Mozuca1_y):
        self.Mozuca_x = Mozuca_x
        self.Mozuca1_y = Mozuca1_y

    @classmethod
    def Mozuca_desde_string(cls, Mozuca2_data_str):
        # data_str es 'x,y'
        Mozuca3_x, Mozuca4_y = map(int, Mozuca2_data_str.split(','))
        return cls(Mozuca3_x, Mozuca4_y)

# Objeto y Uso
Mozuca5_c = Mozuca119_Coordenada.Mozuca_desde_string("10,20")
print(f"119. Inicialización Alternativa: X={Mozuca5_c.Mozuca_x}")