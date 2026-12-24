from fastapi.testclient import TestClient

from main import app

cliente = TestClient(app)


def test_envio_entregado_no_vuelve_a_en_ruta():
    respuesta = cliente.post("/envios/TRU-20931/eventos", json={"estado": "En ruta"})
    assert respuesta.status_code == 409
    assert cliente.get("/envios/TRU-20931").json()["estado"] == "Entregado"


def test_incidencia_reprogramada_vuelve_a_en_ruta():
    incidencia = cliente.post("/envios/AQP-10577/eventos", json={"estado": "Incidencia"})
    assert incidencia.status_code == 201
    respuesta = cliente.post("/envios/AQP-10577/eventos", json={"estado": "En ruta"})
    assert respuesta.status_code == 201
    assert respuesta.json()["estado"] == "En ruta"
