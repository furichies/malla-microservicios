"""Microservicio de Oscar (oscar) para la malla del aula."""

import json
from pathlib import Path

from flask import Flask, jsonify

BASE_DIR = Path(__file__).resolve().parent
METADATA = json.loads((BASE_DIR / "servicio.json").read_text(encoding="utf-8"))

# Personaliza estas variables: la central mostrará el mensaje y los campos extra
# en tu tarjeta. Puedes añadir más claves al diccionario EXTRA.
MENSAJE = "¡Hola! Soy Oscar y éste es mi microservicio de prueba en la malla"
EXTRA = {
    "ciudad": "Sevilla",
    "lenguaje_favorito": "Python",
}

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "alumno": METADATA["alumno"],
        "servicio": METADATA["servicio"],
    })


@app.get("/saludo")
def saludo():
    return jsonify({
        "alumno": METADATA["alumno"],
        "nombre": METADATA["nombre"],
        "servicio": METADATA["servicio"],
        "mensaje": MENSAJE,
        "version": METADATA["version"],
        **EXTRA,
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(METADATA.get("puerto", 8000)))
