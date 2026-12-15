# actualizar.py - Se ejecuta solo cada día a las 08:00
# Busca en Noblejas, JCCM e IDAE y añade la ayuda nueva sola con su enlace exacto
import requests, json
from datetime import datetime

def buscar_en_web(url, palabras, nombre, para, quien, que, donde, enlace_exacto):
    try:
        r = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
        texto = r.text.lower()
        for p in palabras:
            if p.lower() in texto:
                return {
                    "nombre": nombre,
                    "para": para,
                    "estado": "ABIERTA",
                    "quien": quien,
                    "que": que,
                    "plazo": "Consultar convocatoria vigente",
                    "donde": donde,
                    "nota": "Detectada automáticamente. Comprobar en la fuente oficial antes de comunicarla.",
                    "enlace": enlace_exacto
                }
    except Exception as e:
        print("Error en", url, e)
    return None

# 1. NOBLEJAS
noblejas = buscar_en_web(
    "https://noblejas.es/?s=ayudas+estudiantes",
    ["ayudas económicas para estudiantes", "ayudas estudiantes"],
    "Ayudas económicas para estudiantes - Curso 2025/2026",
    "vecinos",
    "Estudiantes empadronados en Noblejas",
    "Gastos de matrícula, residencia y material",
    "Ayuntamiento de Noblejas",
    "https://noblejas.es/?s=ayudas+estudiantes"
)

# 2. JCCM - VIVIENDA JOVEN
jccm_vivienda = buscar_en_web(
    "https://www.jccm.es/tramitesygestiones/ayudas-adquisicion-vivienda-jovenes",
    ["adquisición de vivienda", "vivienda por jóvenes"],
    "Ayudas a la adquisición de vivienda por jóvenes en municipios de menos de 5.000 hab.",
    "vecinos",
    "Mayores de edad y menores de 35 años, sin vivienda en propiedad",
    "Hasta 10.800 €, máximo 20% del precio de compra",
    "Sede electrónica JCCM",
    "https://www.jccm.es/tramitesygestiones/ayudas-adquisicion-vivienda-jovenes"
)

# 3. JCCM - AUTOCONSUMO
jccm_auto = buscar_en_web(
    "https://www.jccm.es/tramitesygestiones/ayudas-autoconsumo",
    ["autoconsumo", "eficiencia energética"],
    "Ayudas autoconsumo y eficiencia energética - JCCM / IDAE",
    "ayto",
    "Ayuntamiento de Noblejas y vecinos",
    "Placas solares, autoconsumo, rehabilitación energética",
    "JCCM / IDAE",
    "https://www.jccm.es/tramitesygestiones/ayudas-autoconsumo"
)

# 4. IDAE - DUS 5000
idae = buscar_en_web(
    "https://www.idae.es/ayudas-y-financiacion/programa-dus-5000",
    ["dus 5000", "programa dus"],
    "Programa DUS 5000 - Energía limpia municipios reto demográfico",
    "ayto",
    "Ayuntamiento de Noblejas",
    "Hasta 85% - 100% si es proyecto integral",
    "IDAE / Fondos NextGenerationEU",
    "https://www.idae.es/ayudas-y-financiacion/programa-dus-5000"
)

try:
    with open("ayudas.json", encoding="utf-8") as f:
        datos = json.load(f)
        actual = datos.get("ayudas", [])
except:
    actual = []

nuevas = [x for x in [noblejas, jccm_vivienda, jccm_auto, idae] if x]
nombres = [a["nombre"] for a in actual]


        for n in nuevas:
    existe = next((a for a in actual if a["nombre"] == n["nombre"]), None)
    if existe and existe.get("estado") in ["AGOTADA", "CERRADA"]:
        print("No se toca, marcada a mano como:", existe["estado"])
        continue
    if n["nombre"] not in nombres:
        actual.append(n)
        print("Añadida nueva:", n["nombre"])
    else:
        print("Ya existe:", n["nombre"])

with open("ayudas.json", "w", encoding="utf-8") as f:
    json.dump({"actualizado": datetime.now().strftime("%d/%m/%Y %H:%M"), "ayudas": actual}, f, ensure_ascii=False, indent=2)

print(f"Guardadas {len(actual)} ayudas")
