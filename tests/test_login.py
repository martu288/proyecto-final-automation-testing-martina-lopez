
import pytest
from utils.datos import leer_json

# Escenarios de login inválido leídos desde data/login_invalido.json
DATOS_LOGIN_INVALIDO = leer_json("login_invalido.json")

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_login_exitoso(driver):
    # Hacer login con el usuario
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login("standard_user", "secret_sauce")
    login_page.esperar_inventario()

    # Validar que se redirigió a la página de inventario
    assert "/inventory.html" in driver.current_url

    # Validar título "Products" y logo "Swag Labs"
    inventario = InventoryPage(driver)
    assert inventario.obtener_titulo() == "Products"
    assert inventario.obtener_logo() == "Swag Labs"


@pytest.mark.parametrize("datos", DATOS_LOGIN_INVALIDO, ids=[d["caso"] for d in DATOS_LOGIN_INVALIDO])
def test_login_invalido(driver, datos):
    # Intentar login con datos inválidos
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login(datos["usuario"], datos["password"])

    # Validar el mensaje de error esperado y que no se entra al inventario
    assert datos["error"] in login_page.obtener_mensaje_error()
    assert "/inventory.html" not in driver.current_url