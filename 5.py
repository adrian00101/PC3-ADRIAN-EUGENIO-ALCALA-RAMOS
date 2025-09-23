def evaluar_alumnos(alumnos):
    aprobados = 0
    desaprobados = 0

    for alumno in alumnos:
        notas = alumno["notas"]
        promedio = sum(notas) / len(notas)

        if promedio >= 4:
            aprobados += 1
        else:
            desaprobados += 1

    return aprobados, desaprobados


# Ejemplo de prueba
if __name__ == "__main__":
    alumnos = [
        {"nombre": "María Pérez", "notas": [8, 9, 7]},
        {"nombre": "Juan López", "notas": [2, 3, 4]},
        {"nombre": "Ana Torres", "notas": [10, 6, 8]},
        {"nombre": "Pedro Gómez", "notas": [1, 2, 3]}
    ]

    aprob, desaprob = evaluar_alumnos(alumnos)
    print(f"Alumnos aprobados: {aprob}")
    print(f"Alumnos desaprobados: {desaprob}")
