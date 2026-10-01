import os
import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    
    driver = webdriver.Chrome()
    driver.maximize_window()
   # Espera implicita
    driver.implicitly_wait(10)
    yield driver 
    # Cerrar el navegador al terminar el test  
    driver.quit()        

# Hook de pytest: se ejecuta después de cada test
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
     # Si el test falló, sacar una captura de pantalla y guardarla en reports/screenshots
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("reports/screenshots", exist_ok=True)
            driver.save_screenshot(f"reports/screenshots/{item.name}.png")