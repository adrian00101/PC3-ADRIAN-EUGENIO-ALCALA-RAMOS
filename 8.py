import requests

def obtener_datos_2025():
    datos = []

    for mes in range(1, 13):  # de enero (1) a diciembre (12)
        url = f"https://api.apis.net.pe/v1/tipo-cambio-sunat?month=5&year=2025"
        try:
            respuesta = requests.get(url, timeout=10)
            respuesta.raise_for_status()  # lanza error si la respuesta no es 200
            registros = respuesta.json()

            # la API devuelve lista de días del mes
            for r in registros:
                datos.append({
                    "fecha": r["fecha"],
                    "compra": float(r["compra"]),
                    "venta": float(r["venta"])
                })

        except requests.RequestException as e:
            print(f"Error al consultar el mes {mes}: {e}")

    return datos


def calcular_estadisticas(datos):
    if not datos:
        print("No se obtuvieron datos.")
        return

    # mínimo compra
    min_compra = min(datos, key=lambda x: x["compra"])
    # máximo venta
    max_venta = max(datos, key=lambda x: x["venta"])
    # máxima diferencia venta - compra
    max_dif = max(datos, key=lambda x: x["venta"] - x["compra"])

    print("\n--- Resultados ---")
    print(f"Compra mínima: {min_compra['compra']} en {min_compra['fecha']}")
    print(f"Venta máxima: {max_venta['venta']} en {max_venta['fecha']}")
    print(f"Máxima diferencia compra/venta: {max_dif['venta'] - max_dif['compra']:.3f} en {max_dif['fecha']}")


if __name__ == "__main__":
    datos = obtener_datos_2025()
    calcular_estadisticas(datos)
