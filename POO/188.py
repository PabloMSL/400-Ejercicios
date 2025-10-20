class Mozuca188_Calculadora:
    @staticmethod
    def Mozuca_sumar_estatico(Mozuca_a, Mozuca1_b):
        return Mozuca_a + Mozuca1_b

    def Mozuca_sumar_instancia(self, Mozuca_a, Mozuca1_b):
        """Llama al método estático desde la instancia."""
        return self.Mozuca_sumar_estatico(Mozuca_a, Mozuca1_b)

# Objeto y Uso
Mozuca2_c = Mozuca188_Calculadora()
print(f"188. Instancia llama a estático: {Mozuca2_c.Mozuca_sumar_instancia(3, 7)}")