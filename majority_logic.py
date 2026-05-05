import json
from collections import Counter

ARCHIVO = "respuestas.json"

def guardar_respuesta(dia, hora):
    try:
        with open(ARCHIVO, "r") as f:
            datos = json.load(f)
    except:
        datos = []

    datos.append({"dia": dia, "hora": hora})

    with open(ARCHIVO, "w") as f:
        json.dump(datos, f, indent=4)


def calcular_mayoria():
    try:
        with open(ARCHIVO, "r") as f:
            datos = json.load(f)
    except:
        return "Sin respuestas aún"

    combinaciones = [f"{d['dia']} - {d['hora']}" for d in datos]

    if not combinaciones:
        return "Sin respuestas aún"

    conteo = Counter(combinaciones)
    opcion, cantidad = conteo.most_common(1)[0]

    return f"Mayoría: {opcion} ({cantidad} votos)"