from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_agregar_producto_al_carrito(driver):
    # Hacer login con el usuario estándar
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login("standard_user", "secret_sauce")
    login_page.esperar_inventario()

    # Agregar el primer producto y guardar su nombre
    inventario = InventoryPage(driver)
    nombre_producto = inventario.agregar_primer_producto()

    # Validar que el contador del carrito muestre 1
    assert inventario.obtener_contador_carrito() == "1"

    # Ir al carrito y validar que esté solo el producto agregado
    inventario.ir_al_carrito()
    assert "/cart.html" in driver.current_url

    carrito = CartPage(driver)
    assert carrito.obtener_nombres_productos() == [nombre_producto]