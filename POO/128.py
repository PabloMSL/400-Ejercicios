class Mozuca128_GeneradorBase:
    def Mozuca_generar(self, Mozuca_prefijo): return f"[{Mozuca_prefijo}]"

class Mozuca128_GeneradorLog(Mozuca128_GeneradorBase):
    def Mozuca_generar(self, Mozuca_prefijo):
        Mozuca1_res_base = super().Mozuca_generar(Mozuca_prefijo)
        return Mozuca1_res_base + " Log OK"

# Objeto y Uso
Mozuca2_gl = Mozuca128_GeneradorLog()
print(f"128. Llamada a super() y propio: {Mozuca2_gl.Mozuca_generar('INFO')}")