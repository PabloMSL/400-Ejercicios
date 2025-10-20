class Mozuca152_Mensaje:
    def Mozuca_imprimir(self, Mozuca_texto, Mozuca1_decorador=""):
        return f"{Mozuca1_decorador} {Mozuca_texto} {Mozuca1_decorador}".strip()

class Mozuca152_MensajeUrgente(Mozuca152_Mensaje):
    def Mozuca_imprimir(self, Mozuca_texto, Mozuca1_decorador="*"):
        # Llama a la implementación del padre, forzando un decorador
        return super().Mozuca_imprimir(Mozuca_texto, Mozuca1_decorador)

# Objeto y Uso
Mozuca2_mu = Mozuca152_MensajeUrgente()
print(f"152. Argumentos opcionales en herencia: {Mozuca2_mu.Mozuca_imprimir('ATENCION')}")