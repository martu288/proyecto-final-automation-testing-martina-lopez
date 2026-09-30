from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://www.saucedemo.com/"


def login(driver, usuario="standard_user", password="secret_sauce"):
    # Abrir la página de login
    driver.get(URL)

       # Completar usuario y contraseña
    driver.find_element(By.ID, "user-name").send_keys(usuario)
    driver.find_element(By.ID, "password").send_keys(password)

     # Hacer clic en el botón de login
    driver.find_element(By.ID, "login-button").click()

     # Espera hasta 10 segundos a que cargue el inventario
    WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))