from selenium.webdriver.common.by import By


class CartPage:
    """Página del carrito de compras."""

    # Localizadores
    ITEMS = (By.CLASS_NAME, "cart_item")
    NOMBRE_ITEM = (By.CLASS_NAME, "inventory_item_name")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver

    def obtener_nombres_productos(self):
        # Devolver una lista con los nombres de los productos del carrito
        items = self.driver.find_elements(*self.ITEMS)
        return [item.find_element(*self.NOMBRE_ITEM).text for item in items]

    def ir_al_checkout(self):
        # Hacer clic en el botón Checkout
        self.driver.find_element(*self.BOTON_CHECKOUT).click()