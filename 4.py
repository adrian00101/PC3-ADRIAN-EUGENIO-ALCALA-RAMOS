# Definición de la clase Rectangulo
class Rectangulo:
    def __init__(self, largo, ancho):
        self.largo = largo
        self.ancho = ancho

    def area(self):
        return self.largo * self.ancho


# Clase Cuadrado que hereda de Rectangulo
class Cuadrado(Rectangulo):
    def __init__(self, lado):
        # Un cuadrado es un rectángulo con lados iguales
        super().__init__(lado, lado)


# Programa de prueba
if __name__ == "__main__":
    # Crear un objeto Rectangulo
    rect = Rectangulo(10, 5)
    print(f"Área del rectángulo (10 x 5): {rect.area()}")

    # Crear un objeto Cuadrado
    cuad = Cuadrado(6)
    print(f"Área del cuadrado (lado 6): {cuad.area()}")
