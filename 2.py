def cargar_alumnos():
    alumnos = []
    try:
        n = int(input("¿Cuántos alumnos desea cargar? "))
    except ValueError:
        print("Debe ingresar un número válido.")
        return alumnos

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


def evaluar_alumnos(alumnos):
    aprobados = 0
    desaprobados = 0
    for alumno in alumnos:
        promedio = sum(alumno["notas"]) / 3
        if promedio >= 4:
            aprobados += 1
        else:
            desaprobados += 1
    print(f"Aprobados: {aprobados}, Desaprobados: {desaprobados}")


def promedio_curso(alumnos):
    total = 0
    cantidad = 0
    for alumno in alumnos:
        total += sum(alumno["notas"])
        cantidad += 3
    if cantidad > 0:
        print(f"Promedio general del curso: {total/cantidad:.2f}")
    else:
        print("No hay alumnos cargados.")


def mejor_peor_promedio(alumnos):
    if not alumnos:
        print("No hay alumnos cargados.")
        return
    promedios = [(a["nombre"], sum(a["notas"]) / 3) for a in alumnos]
    mejor = max(promedios, key=lambda x: x[1])
    peor = min(promedios, key=lambda x: x[1])
    print(f"Mejor promedio: {mejor[0]} con {mejor[1]:.2f}")
    print(f"Peor promedio: {peor[0]} con {peor[1]:.2f}")


def buscar_alumno(alumnos):
    if not alumnos:
        print("No hay alumnos cargados.")
        return
    nombre = input("Ingrese nombre (o parte del nombre) a buscar: ")
    encontrados = []
    for alumno in alumnos:
        if nombre.lower() in alumno["nombre"].lower():
            promedio = sum(alumno["notas"]) / 3
            encontrados.append((alumno["nombre"], alumno["notas"], promedio))

    if encontrados:
        for e in encontrados:
            print(f"{e[0]} → Notas: {e[1]} → Promedio: {e[2]:.2f}")
    else:
        print("No se encontraron coincidencias.")



# programa principal con el menu

def menu():
    alumnos = []
    while True:
        print("\n--- MENÚ ---")
        print("1. Cargar alumnos")
        print("2. Ver aprobados y desaprobados")
        print("3. Promedio del curso")
        print("4. Mejor y peor promedio")
        print("5. Buscar alumno por nombre")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            alumnos = cargar_alumnos()
        elif opcion == "2":
            evaluar_alumnos(alumnos)
        elif opcion == "3":
            promedio_curso(alumnos)
        elif opcion == "4":
            mejor_peor_promedio(alumnos)
        elif opcion == "5":
            buscar_alumno(alumnos)
        elif opcion == "0":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()
