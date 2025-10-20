class Mozuca117_BasePago:
    def Mozuca_procesar_pago(self, Mozuca_monto):
        raise NotImplementedError("Debe ser implementado por subclase")

class Mozuca117_Tarjeta(Mozuca117_BasePago):
    def Mozuca_procesar_pago(self, Mozuca_monto):
        return f"Pagando ${Mozuca_monto} con tarjeta."

# Objeto y Uso
Mozuca1_t = Mozuca117_Tarjeta()
print(f"117. Clase Abstracta (Simulada): {Mozuca1_t.Mozuca_procesar_pago(50)}")