Mozuca_contenido = ["log_init", "data_load", "error_fatal", "process_end"]
Mozuca1_clave_error = "error"
Mozuca2_linea_err = ""

# Ciclo for para simular la búsqueda de un error
print(f"\nEjercicio 84: Búsqueda de '{Mozuca1_clave_error}'")
for Mozuca3_linea in Mozuca_contenido:
    if Mozuca1_clave_error in Mozuca3_linea:
        Mozuca2_linea_err = Mozuca3_linea
        print(f"¡Error Mozuca encontrado en línea: {Mozuca2_linea_err}!")
        break