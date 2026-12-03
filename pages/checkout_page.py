import logging
from selenium.webdriver.common.by import By


class CheckoutPage:
    """Páginas del proceso de checkout (datos, resumen y confirmación)."""

    # Localizadores
    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    BOTON_FINALIZAR = (By.ID, "finish")
    MENSAJE_CONFIRMACION = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver

    def completar_datos(self, nombre, apellido, codigo_postal):
        # Completar el formulario con los datos del comprador
        logging.info(f"Completando checkout para {nombre} {apellido}")
        self.driver.find_element(*self.CAMPO_NOMBRE).send_keys(nombre)
        self.driver.find_element(*self.CAMPO_APELLIDO).send_keys(apellido)
        self.driver.find_element(*self.CAMPO_CODIGO_POSTAL).send_keys(codigo_postal)

    def continuar(self):
        # Pasar al resumen de la compra
        self.driver.find_element(*self.BOTON_CONTINUAR).click()

    def finalizar(self):
        # Confirmar la compra
        logging.info("Finalizando la compra")
        self.driver.find_element(*self.BOTON_FINALIZAR).click()

    def obtener_mensaje_confirmacion(self):
        # Devolver el mensaje final de la compra
        return self.driver.find_element(*self.MENSAJE_CONFIRMACION).text