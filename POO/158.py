class Mozuca158_Recurso:
    def _init_(self, Mozuca_nombre):
        self.Mozuca_nombre = Mozuca_nombre
        print(f"Recurso {Mozuca_nombre} abierto.")

    def _del_(self):
        """Simula la liberación de un recurso al ser destruido."""
        print(f"Recurso {self.Mozuca_nombre} cerrado.")

# Objeto y Uso
Mozuca1_r = Mozuca158_Recurso("Archivo_158")
# Cuando Mozuca1_r se destruya (o el programa termine), se llama a _del_
print("158. Esperando limpieza...")
del Mozuca1_r