def mejor_peor_promedio(alumnos):
    if not alumnos:
        return None, None  # Si la lista está vacía

    # Inicializamos con el primero
    mejor = peor = alumnos[0]
    mejor_prom = peor_prom = sum(alumnos[0]["notas"]) / len(alumnos[0]["notas"])

    for alumno in alumnos[1:]:
        promedio = sum(alumno["notas"]) / len(alumno["notas"])
        if promedio > mejor_prom:
            mejor = alumno
            mejor_prom = promedio
        if promedio < peor_prom:
            peor = alumno
            peor_prom = promedio

    return (mejor["nombre"], mejor_prom), (peor["nombre"], peor_prom)


# Ejemplo de prueba
if __name__ == "__main__":
    alumnos = [
        {"nombre": "MJuanito", "notas": [8, 9, 7]},
        {"nombre": "Jacinta", "notas": [2, 3, 4]},
        {"nombre": "Daniel", "notas": [10, 6, 8]},
        {"nombre": "Adrian", "notas": [1, 2, 3]}
    ]

    mejor, peor = mejor_peor_promedio(alumnos)
    print(f"Mejor promedio: {mejor[0]} con {mejor[1]:.2f}")
    print(f"Peor promedio: {peor[0]} con {peor[1]:.2f}")
