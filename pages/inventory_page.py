import logging
from selenium.webdriver.common.by import By


class InventoryPage:
    """Página de inventario (listado de productos)."""

    # Localizadores
    TITULO = (By.CLASS_NAME, "title")
    LOGO = (By.CLASS_NAME, "app_logo")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRE_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")
    PRECIO_PRODUCTO = (By.CLASS_NAME, "inventory_item_price")
    BOTON_AGREGAR = (By.TAG_NAME, "button")
    MENU = (By.ID, "react-burger-menu-btn")
    FILTRO = (By.CLASS_NAME, "product_sort_container")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    LINK_CARRITO = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver

    def obtener_titulo(self):
        # Devolver el texto del título de la sección
        return self.driver.find_element(*self.TITULO).text

    def obtener_logo(self):
        # Devolver el texto del logo
        return self.driver.find_element(*self.LOGO).text

    def obtener_productos(self):
        # Devolver la lista de todos los productos
        return self.driver.find_elements(*self.PRODUCTOS)

    def obtener_nombre_y_precio_primero(self):
        # Devolver nombre y precio del primer producto
        primero = self.obtener_productos()[0]
        nombre = primero.find_element(*self.NOMBRE_PRODUCTO).text
        precio = primero.find_element(*self.PRECIO_PRODUCTO).text
        return nombre, precio

    def menu_visible(self):
        # Verificar que el menú se vea en pantalla
        return self.driver.find_element(*self.MENU).is_displayed()

    def filtro_visible(self):
        # Verificar que el filtro de ordenamiento se vea en pantalla
        return self.driver.find_element(*self.FILTRO).is_displayed()

    def agregar_primer_producto(self):
        # Agregar el primer producto al carrito y devolver su nombre
        primero = self.obtener_productos()[0]
        nombre = primero.find_element(*self.NOMBRE_PRODUCTO).text
        primero.find_element(*self.BOTON_AGREGAR).click()
        logging.info(f"Producto agregado al carrito: {nombre}")
        return nombre

    def obtener_contador_carrito(self):
        # Devolver el número que muestra el globito del carrito
        return self.driver.find_element(*self.CONTADOR_CARRITO).text

    def ir_al_carrito(self):
        # Hacer clic en el ícono del carrito
        logging.info("Yendo al carrito")
        self.driver.find_element(*self.LINK_CARRITO).click()