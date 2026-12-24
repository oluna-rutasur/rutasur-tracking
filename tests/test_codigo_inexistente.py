from fastapi.testclient import TestClient

 

from main import app

 

cliente = TestClient(app)

 

def test_codigo_inexistente_devuelve_404_con_mensaje_claro():

    respuesta = cliente.get("/envios/LIM-99999")

    assert respuesta.status_code == 404

    assert respuesta.json()["detail"] == (

        "No encontramos un envío con el código LIM-99999. "

        "Revisa el código e inténtalo de nuevo."

    )
