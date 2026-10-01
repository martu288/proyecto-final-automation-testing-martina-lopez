# Pre-entrega Automation Testing - Martina López

## Propósito del proyecto
Automatizar pruebas sobre el sitio [saucedemo.com](https://www.saucedemo.com)
para validar el login, el catálogo de productos y el carrito de compras.

## Tecnologías utilizadas
- Python
- Pytest
- Selenium WebDriver
- pytest-html (reportes)
- Git y GitHub

## Estructura del proyecto
- `tests/`: casos de prueba (login, inventario y carrito)
- `utils/`: funciones auxiliares (login reutilizable)
- `reports/`: reporte HTML y capturas de pantalla de los tests que fallan
- `conftest.py`: configuración del navegador y captura automática en caso de fallo
- `pytest.ini`: configuración de pytest

## Instalación de dependencias
1. Clonar el repositorio
2. Crear y activar el entorno virtual:
```
   python -m venv venv
   venv\Scripts\activate
```
3. Instalar dependencias:
```
   pip install -r requirements.txt
```

## Cómo ejecutar las pruebas
```
pytest
```
El reporte se genera en `reports/reporte.html`.


## Evidencias
- `reports/reporte.html`: reporte HTML de la última ejecución.
- `reports/ejecucion.log`: log con cada paso de las pruebas.
- `reports/screenshots/`: capturas automáticas cuando un test falla.
  La captura incluida se generó forzando un fallo en el test de login para comprobar que la captura automática funciona.