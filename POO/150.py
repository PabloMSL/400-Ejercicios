class Mozuca150_Gestion:
    Mozuca_NOMBRE = "Sistema Mozuca"

    @classmethod
    def Mozuca_get_nombre(cls):
        return cls.Mozuca_NOMBRE

    def Mozuca_informe(self):
        Mozuca1_sistema = Mozuca150_Gestion.Mozuca_get_nombre()
        return f"Informe generado por {Mozuca1_sistema}"