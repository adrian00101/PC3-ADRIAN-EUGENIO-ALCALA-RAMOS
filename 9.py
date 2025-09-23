import random
from pyfiglet import Figlet

def programa_figlet():
    figlet = Figlet()

    # obtener todas las fuentes disponibles
    fuentes = figlet.getFonts()

    # preguntar al usuario por una fuente
    fuente_usuario = input("Ingrese el nombre de una fuente (o presione Enter para aleatoria): ")

    if fuente_usuario and fuente_usuario in fuentes:
        fuente_seleccionada = fuente_usuario
    else:
        fuente_seleccionada = random.choice(fuentes)
        print(f"Fuente seleccionada aleatoriamente: {fuente_seleccionada}")

    # establecer la fuente seleccionada
    
    figlet.setFont(font=fuente_seleccionada)

    # solicitar el texto al usuario
    texto = input("Ingrese el texto que desea imprimir: ")

    # imprimir el texto en ASCII art
    print(figlet.renderText(texto))


if __name__ == "__main__":
    programa_figlet()
