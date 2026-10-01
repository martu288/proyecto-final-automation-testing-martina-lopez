from selenium.webdriver.common.by import By
from utils.login import login


def test_inventario(driver):
    # Hacer login para entrar al inventario.
    login(driver)

    # Validar el título de la página
    assert driver.title == "Swag Labs"

    # Validar que haya al menos un producto visible.
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0

    # Validar que estén presentes el menú y el filtro de ordenamiento
    menu = driver.find_element(By.ID, "react-burger-menu-btn")
    assert menu.is_displayed()

    filtro = driver.find_element(By.CLASS_NAME, "product_sort_container")
    assert filtro.is_displayed()

    # Obtener nombre y precio del primer producto
    nombre = productos[0].find_element(By.CLASS_NAME, "inventory_item_name").text
    precio = productos[0].find_element(By.CLASS_NAME, "inventory_item_price").text
    print(f"Primer producto: {nombre} - {precio}")

    # Validar que el nombre no esté vacío y que el precio tenga el signo $
    assert nombre != ""
    assert precio.startswith("$")