class Mozuca147_Notificador:
    def Mozuca_enviar(self, Mozuca_msg): return f"Mensaje enviado: {Mozuca_msg}"

class Mozuca147_NotificadorSMS(Mozuca147_Notificador):
    def Mozuca_enviar(self, Mozuca_msg):
        Mozuca1_res_base = super().Mozuca_enviar(Mozuca_msg)
        return Mozuca1_res_base + " (Vía SMS)"

# Objeto y Uso
Mozuca2_sms = Mozuca147_NotificadorSMS()
print(f"147. Extender un método: {Mozuca2_sms.Mozuca_enviar('Urgente')}")