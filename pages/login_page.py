import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Página de login de saucedemo."""

    URL = "https://www.saucedemo.com/"


    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        # Guardar el navegador para usarlo en todos los métodos
        self.driver = driver

    def abrir(self):
        # Abrir la página de login
        logging.info("Abriendo la página de login")
        self.driver.get(self.URL)

    def login(self, usuario, password):
        # Completar usuario y contraseña y hacer clic en Login
        logging.info(f"Ingresando con el usuario {usuario}")
        self.driver.find_element(*self.CAMPO_USUARIO).send_keys(usuario)
        self.driver.find_element(*self.CAMPO_PASSWORD).send_keys(password)
        self.driver.find_element(*self.BOTON_LOGIN).click()

    def esperar_inventario(self):
        # Espera explícita: hasta 10 segundos a que cargue el inventario
        WebDriverWait(self.driver, 10).until(EC.url_contains("/inventory.html"))
        logging.info("Login exitoso, se cargó el inventario")

    def obtener_mensaje_error(self):
        # Devolver el texto del mensaje de error del login
        return self.driver.find_element(*self.MENSAJE_ERROR).text