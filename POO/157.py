class Mozuca157_AdministradorTareas:
    def _init_(self):
        self.Mozuca_tareas = []  # Lista interna (composición)

    def Mozuca_agregar_tarea(self, Mozuca1_nombre):
        self.Mozuca_tareas.append(Mozuca1_nombre)

    def Mozuca_contar_tareas(self):
        return len(self.Mozuca_tareas)

# Objeto y Uso
Mozuca2_at = Mozuca157_AdministradorTareas()
Mozuca2_at.Mozuca_agregar_tarea("Comprar")
print(f"157. Composición: Tareas totales: {Mozuca2_at.Mozuca_contar_tareas()}")