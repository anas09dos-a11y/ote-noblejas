# actualizar.py - Se ejecuta solo cada día a las 08:00
import requests, json
from datetime import datetime

def buscar_noblejas():
    ayudas = []
    try:
        r = requests.get("https://noblejas.es", timeout=20)
        texto = r.text.lower()
        if "ayudas económicas para estudiantes" in texto:
            ayudas.append({
                "nombre": "Ayudas económicas para estudiantes - Curso 2025/2026",
                "para": "vecinos", "estado": "ABIERTA",
                "quien": "Estudiantes empadronados en Noblejas",
                "que": "Gastos de matrícula, residencia y material",
                "plazo": "15 de diciembre de 2026",
                "donde": "Ayuntamiento de Noblejas",
                "nota": "Detectada automáticamente en noblejas.es",
                "enlace": "https://noblejas.es"
            })
    except Exception as e:
        print("Error:", e)
    return ayudas

try:
    with open("ayudas.json", encoding="utf-8") as f:
        actual = json.load(f)["ayudas"]
except:
    actual = []

nuevas = buscar_noblejas()
nombres = [a["nombre"] for a in actual]
for n in nuevas:
    if n["nombre"] not in nombres:
        actual.append(n)

with open("ayudas.json","w",encoding="utf-8") as f:
    json.dump({"actualizado": datetime.now().strftime("%d/%m/%Y %H:%M"), "ayudas": actual}, f, ensure_ascii=False, indent=2)
print(f"Guardadas {len(actual)} ayudas")
