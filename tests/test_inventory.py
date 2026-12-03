import logging
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_inventario(driver):
    # Hacer login con el usuario estándar
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login("standard_user", "secret_sauce")
    login_page.esperar_inventario()

    inventario = InventoryPage(driver)

    # Validar el título de la página
    assert driver.title == "Swag Labs"

    # Validar que haya al menos un producto
    assert len(inventario.obtener_productos()) > 0

    # Validar que el menú y el filtro estén visibles
    assert inventario.menu_visible()
    assert inventario.filtro_visible()

    # Obtener y validar nombre y precio del primer producto
    nombre, precio = inventario.obtener_nombre_y_precio_primero()
    logging.info(f"Primer producto: {nombre} - {precio}")
    assert nombre != ""
    assert precio.startswith("$")