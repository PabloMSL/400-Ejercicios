class Mozuca126_Contador:
    Mozuca_CONTEO_GLOBAL = 0

    def _init_(self):
        # Incrementa el conteo de clase cada vez que se crea una instancia
        Mozuca126_Contador.Mozuca_CONTEO_GLOBAL += 1

    @classmethod
    def Mozuca_get_global(cls):
        return cls.Mozuca_CONTEO_GLOBAL

# Objeto y Uso
Mozuca1_c1 = Mozuca126_Contador()
Mozuca2_c2 = Mozuca126_Contador()
print(f"126. Modificar Atributo de Clase: {Mozuca126_Contador.Mozuca_get_global()}")