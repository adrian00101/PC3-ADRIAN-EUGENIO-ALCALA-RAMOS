def promedio_curso(alumnos):
    total_notas = 0
    cantidad_notas = 0

    for alumno in alumnos:
        total_notas += sum(alumno["notas"])
        cantidad_notas += len(alumno["notas"])

    if cantidad_notas == 0:
        return 0  # Evita división por cero si no hay alumnos

    return total_notas / cantidad_notas


# Ejemplo de prueba
if __name__ == "__main__":
    alumnos = [
        {"nombre": "MJuanito", "notas": [8, 9, 7]},
        {"nombre": "Jacinta", "notas": [2, 3, 4]},
        {"nombre": "Daniel", "notas": [10, 6, 8]},
        {"nombre": "Adrian", "notas": [1, 2, 3]}
    ]

    promedio = promedio_curso(alumnos)
    print(f"Promedio total del curso: {promedio:.2f}")
