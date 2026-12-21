"""Script de monitoreo de interfaces con timestamps y control de excepciones."""
import csv
import datetime

# Simulación de estado de interfaces de TelcoData Global
interfaces = [
    {"dispositivo": "Router-Core-01", "interfaz": "Gi0/1", "estado": "UP", "latencia_ms": 12},
    {"dispositivo": "Switch-Edge-01", "interfaz": "Gi0/2", "estado": "ALERTA", "latencia_ms": 78},
    {"dispositivo": "Router-Core-02", "interfaz": "Gi0/3", "estado": "DOWN", "latencia_ms": 0},
]

resultados = []
campos = ["timestamp", "dispositivo", "interfaz", "estado", "latencia_ms", "severidad"]

for item in interfaces:
    try:
        # Marca temporal estandarizada (timestamp)
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        estado = item["estado"]
        latencia = item["latencia_ms"]

        # Clasificación por severidad (umbral de referencia: 50 ms)
        if estado == "DOWN":
            severidad = "CRITICAL"
        elif estado == "ALERTA" or latencia > 50:
            severidad = "WARNING"
        else:
            severidad = "INFO"

        resultados.append({
            "timestamp": ts,
            "dispositivo": item["dispositivo"],
            "interfaz": item["interfaz"],
            "estado": estado,
            "latencia_ms": latencia,
            "severidad": severidad,
        })
        print(f"{ts} [{severidad}] {item['dispositivo']} {item['interfaz']} | {estado} | {latencia} ms")

    except KeyError as error:
        print(f"[ERROR] Falta el campo {error} en el registro.")

# Exportación estructurada a CSV
try:
    with open("reporte_interfaces.csv", "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(resultados)
    print("Reporte guardado en reporte_interfaces.csv")
except OSError as error:
    print(f"[ERROR] No se pudo guardar el CSV: {error}")