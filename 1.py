def main():
    while True:
        try:
            fraccion = input("Ingrese la fracción en formato X/Y: ")
            x, y = fraccion.split("/")

            # Conversión a enteros
            x = int(x)
            y = int(y)

            # Validaciones
            if y == 0:
                raise ZeroDivisionError
            if x > y:
                raise ValueError

            porcentaje = round((x / y) * 100)

            # Casos especiales
            if porcentaje <= 1:
                print("E")
            elif porcentaje >= 99:
                print("F")
            else:
                print(f"{porcentaje}%")

            break  # Salir del bucle si todo fue correcto

        except ValueError:
            print("Error: Ingrese solo enteros válidos y asegúrese que X ≤ Y.")
        except ZeroDivisionError:
            print("Error: No se puede dividir entre 0.")

if __name__ == "__main__":
    main()