def buscar_alumno(alumnos, nombre_busqueda):
    resultados = []

    for alumno in alumnos:
        if nombre_busqueda.lower() in alumno["nombre"].lower():
            promedio = sum(alumno["notas"]) / len(alumno["notas"])
            resultados.append({
                "nombre": alumno["nombre"],
                "notas": alumno["notas"],
                "promedio": promedio
            })

    return resultados


# Ejemplo de prueba
if __name__ == "__main__":
    alumnos = [
       {"nombre": "MJuanito", "notas": [8, 9, 7]},
        {"nombre": "Jacinta", "notas": [2, 3, 4]},
        {"nombre": "Daniel", "notas": [10, 6, 8]},
        {"nombre": "Adrian", "notas": [1, 2, 3]}
    ]

    busqueda = input("Ingrese el nombre (completo o parcial) a buscar: ")
    encontrados = buscar_alumno(alumnos, busqueda)

    if encontrados:
        print("\nResultados de la búsqueda:")
        for alumno in encontrados:
            print(f"{alumno['nombre']} → Notas: {alumno['notas']} → Promedio: {alumno['promedio']:.2f}")
    else:
        print("No se encontraron coincidencias.")
