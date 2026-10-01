from selenium.webdriver.common.by import By
from utils.login import login


def test_agregar_producto_al_carrito(driver):
    # Hacer login para entrar al inventario
    login(driver)

    # Tomar el primer producto y guardar su nombre para compararlo después
    primer_producto = driver.find_elements(By.CLASS_NAME, "inventory_item")[0]
    nombre_producto = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text

    # Hacer clic en el botón "Add to cart" del primer producto
    primer_producto.find_element(By.TAG_NAME, "button").click()

    # Validar que el contador del carrito muestre 1
    contador = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert contador.text == "1"

    # Ir al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    assert "/cart.html" in driver.current_url

    # Validar que haya un solo producto y que sea el que agregamos
    items = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(items) == 1

    nombre_en_carrito = items[0].find_element(By.CLASS_NAME, "inventory_item_name").text
    assert nombre_en_carrito == nombre_producto