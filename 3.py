def cargar_alumnos():
    alumnos = []

    # pedimos la cantidad de alumnos con validación
    while True:
        try:
            n = int(input("¿Cuántos alumnos desea cargar? "))
            if n > 0:
                break
            
            else:
                print("Debe ingresar un número mayor que 0.")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")

    # Cargar los datos de cada alumno
    for i in range(n):
        print(f"\nAlumno {i+1}:")
        nombre = input("Ingrese el nombre completo: ")

        notas = []
        for j in range(3):
            while True:
                try:
                    nota = float(input(f"Ingrese la nota {j+1} (0 a 10): "))
                    if 0 <= nota <= 10:
                        notas.append(nota)
                        break
                    else:
                        print("La nota debe estar entre 0 y 10.")
                except ValueError:
                    print("Error: Ingrese un número válido.")

        alumnos.append({"nombre": nombre, "notas": notas})

    return alumnos


# Programa de prueba
if __name__ == "__main__":
    listado = cargar_alumnos()
    print("\nListado de alumnos cargados:")
    for alumno in listado:
        print(f"{alumno['nombre']} → Notas: {alumno['notas']}")
