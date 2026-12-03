import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.datos import leer_json

# Datos de compradores leídos desde data/checkout.json
DATOS_CHECKOUT = leer_json("checkout.json")


@pytest.mark.parametrize("comprador", DATOS_CHECKOUT, ids=[d["nombre"] for d in DATOS_CHECKOUT])
def test_checkout_completo(driver, comprador):
    # Hacer login con el usuario estándar
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login("standard_user", "secret_sauce")
    login_page.esperar_inventario()

    # Agregar el primer producto e ir al carrito
    inventario = InventoryPage(driver)
    inventario.agregar_primer_producto()
    inventario.ir_al_carrito()

    # Iniciar el checkout
    carrito = CartPage(driver)
    carrito.ir_al_checkout()

    # Completar los datos del comprador y continuar
    checkout = CheckoutPage(driver)
    checkout.completar_datos(comprador["nombre"], comprador["apellido"], comprador["codigo_postal"])
    checkout.continuar()
    assert "checkout-step-two.html" in driver.current_url

    # Finalizar la compra y validar el mensaje de confirmación
    checkout.finalizar()
    assert checkout.obtener_mensaje_confirmacion() == "Thank you for your order!"