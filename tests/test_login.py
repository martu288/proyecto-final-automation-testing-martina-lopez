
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


def test_login_invalido(driver):
    # Intentar login con una contraseña incorrecta
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login("standard_user", "clave_incorrecta")

    # Validar que aparece el mensaje de error y que no se entra al inventario
    assert "do not match" in login_page.obtener_mensaje_error()
    assert "/inventory.html" not in driver.current_url