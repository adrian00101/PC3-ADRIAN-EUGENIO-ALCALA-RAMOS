import requests
import zipfile
import os

def descargar_imagen(url, nombre_imagen="imagen.jpg"):
    try:
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()  # Error si la descarga falla
        with open(nombre_imagen, "wb") as f:
            f.write(respuesta.content)
        print(f"Imagen descargada como {nombre_imagen}")
        return nombre_imagen
    except requests.RequestException as e:
        print("Error al descargar la imagen:", e)
        return None


def comprimir_imagen(nombre_imagen, nombre_zip="imagen.zip"):
    try:
        with zipfile.ZipFile(nombre_zip, "w") as archivo_zip:
            archivo_zip.write(nombre_imagen, os.path.basename(nombre_imagen))
        print(f"Imagen comprimida en {nombre_zip}")
    except Exception as e:
        print("Error al comprimir la imagen:", e)


def descomprimir_zip(nombre_zip="imagen.zip", carpeta_salida="imagenes_extraidas"):
    try:
        with zipfile.ZipFile(nombre_zip, "r") as archivo_zip:
            archivo_zip.extractall(carpeta_salida)
        print(f"Imagen descomprimida en la carpeta {carpeta_salida}")
    except Exception as e:
        print("Error al descomprimir el archivo:", e)


if __name__ == "__main__":
    # Aquí pegas el link de la imagen que te agrade
    url_imagen = "https://images.unsplash.com/photo-1546527868-ccb7ee7dfa6a?q=80&w=2070&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D"

    # Paso 1: Descargar
    nombre_img = descargar_imagen(url_imagen)

    # Paso 2: Comprimir en zip
    if nombre_img:
        comprimir_imagen(nombre_img)

    # Paso 3: Descomprimir
    descomprimir_zip()
