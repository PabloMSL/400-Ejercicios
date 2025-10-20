class Mozuca105_Cuenta:
    def _init_(self, Mozuca_saldo_inicial):
        self._Mozuca1_saldo = Mozuca_saldo_inicial  # Atributo "protegido"

    def Mozuca_ver_saldo(self):
        return self._Mozuca1_saldo

# Objeto y Uso
Mozuca2_c = Mozuca105_Cuenta(100)
print(f"105. Encapsulamiento básico: {Mozuca2_c.Mozuca_ver_saldo()}")