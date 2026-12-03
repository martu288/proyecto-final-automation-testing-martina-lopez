import os
import logging
from datetime import datetime

import pytest
import pytest_html
from selenium import webdriver


@pytest.fixture
def driver():
    # Abrir Chrome, maximizarlo y definir una espera implícita de 10 segundos
    logging.info("Abriendo navegador Chrome")
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    # Cerrar el navegador al terminar el test
    logging.info("Cerrando navegador")
    driver.quit()


# Hook de pytest: se ejecuta después de cada test
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Si el test falló, sacar una captura de pantalla
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            # Nombre de la captura: nombre del test + fecha y hora
            fecha_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            nombre_archivo = f"{item.name}_{fecha_hora}.png"
            os.makedirs("reports/screenshots", exist_ok=True)
            ruta = os.path.join("reports", "screenshots", nombre_archivo)
            driver.save_screenshot(ruta)
            logging.error(f"Test fallido: {item.name}. Captura guardada en {ruta}")

            # Agregar la captura dentro del reporte HTML
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(driver.get_screenshot_as_base64()))
            report.extras = extras