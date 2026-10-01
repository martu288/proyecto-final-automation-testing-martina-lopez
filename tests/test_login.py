from selenium.webdriver.common.by import By
from utils.login import login


def test_login_exitoso(driver):
    # Hacer login con el usuario estándar
    login(driver)

    # Validar que se redirigió a la página de inventario
    assert "/inventory.html" in driver.current_url

    # Validar que el título de la sección diga "Products"
    titulo = driver.find_element(By.CLASS_NAME, "title")
    assert titulo.text == "Products"
    

    # Validar que el logo diga "Swag Labs"
    logo = driver.find_element(By.CLASS_NAME, "app_logo")
    assert logo.text == "Swag Labs"