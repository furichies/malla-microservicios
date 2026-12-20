"""Pruebas del microservicio de Tecducatio (tecducatio)."""

import sys
from pathlib import Path

import pytest

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from app import METADATA, app  # noqa: E402


@pytest.fixture()
def cliente():
    app.config.update(TESTING=True)
    return app.test_client()


def test_metadatos():
    assert METADATA["alumno"] == "tecducatio"
    assert METADATA["nombre"] == "Tecducatio"
    assert METADATA["servicio"] == "api-tecducatio"
    assert METADATA["puerto"] == 8000


def test_health(cliente):
    respuesta = cliente.get("/health")
    assert respuesta.status_code == 200
    datos = respuesta.get_json()
    assert datos["status"] == "ok"
    assert datos["alumno"] == "tecducatio"
    assert datos["servicio"] == "api-tecducatio"


def test_saludo_cumple_contrato(cliente):
    respuesta = cliente.get("/saludo")
    assert respuesta.status_code == 200
    datos = respuesta.get_json()
    assert datos["alumno"] == "tecducatio"
    assert datos["nombre"] == "Tecducatio"
    assert datos["servicio"] == "api-tecducatio"
    assert isinstance(datos["mensaje"], str) and datos["mensaje"].strip()
    assert isinstance(datos["version"], str) and datos["version"].strip()


def test_saludo_esta_personalizado(cliente):
    datos = cliente.get("/saludo").get_json()
    assert "Mi ciudad" not in datos.get("ciudad", "")
    assert len(datos["mensaje"]) > len("Hola desde el microservicio de Tecducatio")


def test_personalizacion_tecducatio(cliente):
    datos = cliente.get("/saludo").get_json()
    assert datos["ciudad"] == "RToledo"
    assert "hobby" in datos
