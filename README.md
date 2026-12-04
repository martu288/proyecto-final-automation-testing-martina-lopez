# Proyecto Final Automation Testing - Martina López

## Propósito del proyecto
Este proyecto consiste en el desarrollo de un framework de automatización de pruebas utilizando Python. Se realizaron pruebas sobre una aplicación web y una API para validar distintos escenarios de funcionamiento.
Para las pruebas se utilizaron:

- **Pruebas de UI** sobre [saucedemo.com](https://www.saucedemo.com) con Selenium WebDriver y el patrón Page Object Model.
- **Pruebas de API** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com) con la librería Requests.
- **Reportes HTML**, **logs** y **capturas automáticas** cuando una prueba falla.

## Tecnologías utilizadas
- Python 3.11
- Pytest
- Selenium WebDriver 
- Requests 
- pytest-html
- Git y GitHub 

## Estructura del proyecto
```
├── data/                    # Datos de prueba externos (JSON)
│   ├── checkout.json        # Compradores para el checkout
│   └── login_invalido.json  # Escenarios de login inválido
├── pages/                   # Page Object Model: una clase por página
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                   # Casos de prueba
│   ├── test_login.py        # Login exitoso y login inválido (3 escenarios)
│   ├── test_inventory.py    # Catálogo de productos
│   ├── test_cart.py         # Agregar producto al carrito
│   ├── test_checkout.py     # Compra completa (parametrizada)
│   └── api/
│       └── test_api_posts.py  # Pruebas de API (GET, POST, DELETE)
├── utils/                   # Funciones auxiliares
│   ├── datos.py             # Lectura de archivos JSON
│   └── api_cliente.py       # Peticiones HTTP a la API
├── reports/                 # Reporte HTML, log y capturas
├── conftest.py              # Configuración del navegador y capturas en caso de fallo
├── pytest.ini               # Configuración de pytest, reporte y logs
└── requirements.txt         # Dependencias
```

## Casos de prueba
**UI (saucedemo.com)**
| Test | Qué valida |
|---|---|
| `test_login_exitoso` | Login correcto, redirección a inventario, título y logo |
| `test_login_invalido` (x3) | Contraseña incorrecta, usuario bloqueado y usuario vacío (escenarios negativos) |
| `test_inventario` | Título, productos, menú, filtro y nombre/precio del primer producto |
| `test_agregar_producto_al_carrito` | Contador del carrito y producto correcto en el carrito |
| `test_checkout_completo` (x2) | Flujo completo de compra con datos de `checkout.json` |

**API (JSONPlaceholder)**
| Test | Método | Qué valida |
|---|---|---|
| `test_get_post_existente` | GET | Código 200 y estructura del JSON |
| `test_get_lista_posts` | GET | Devuelve una lista de 100 posts |
| `test_get_post_inexistente` | GET | Escenario de error: código 404 |
| `test_crear_post` | POST | Código 201 y datos creados |
| `test_eliminar_post` | DELETE | Código 200 |
| `test_post_y_su_autor_encadenados` | GET + GET | Encadenamiento: usa el `userId` del post para pedir su autor |

## Instalación de dependencias
1. Clonar el repositorio:
   ```
   git clone https://github.com/martu288/proyecto-final-automation-testing-martina-lopez.git
   cd proyecto-final-automation-testing-martina-lopez
   ```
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
| Qué correr | Comando |
|---|---|
| Todas las pruebas | `python -m pytest` |
| Solo UI | `python -m pytest tests --ignore=tests/api` |
| Solo API | `python -m pytest tests/api` |
| Un archivo | `python -m pytest tests/test_login.py` |

> Se usa `python -m pytest` en lugar de `pytest` para evitar bloqueos de algunos antivirus sobre `pytest.exe`.

## Cómo interpretar los reportes
- **`reports/reporte.html`** (abrir en el navegador):
  - El resumen de arriba muestra cuántos tests pasaron (**Passed**, en verde) y cuántos fallaron (**Failed**, en rojo).
  - La tabla muestra cada test con su **resultado** y su **duración**.
  - Al desplegar un test se ve su log. Si falló, se ve el **error** (qué se esperaba y qué se obtuvo) y la **captura de pantalla** del momento del fallo.
- **`reports/ejecucion.log`**: registro con hora de cada paso (apertura del navegador, login, productos agregados, peticiones a la API y sus códigos de respuesta). Permite consultar los pasos ejecutados durante las pruebas y facilita la identificacion de errores.
- **`reports/screenshots/`**: capturas de los tests fallidos, con el nombre del test y la fecha y hora (por ejemplo `test_login_exitoso_2026-12-03_20-28-34.png`). En el repositorio se incluyen algunas capturas como evidencia de las pruebas realizadas: una corresponde a un fallo provocado intencionalmente para verificar la funcionalidad y otra a un problema de sincronización que posteriormente se corrigió mediante una espera explícita.

## Control de versiones
Para organizar el desarrollo se trabajó con ramas específicas para cada funcionalidad o corrección. Una vez finalizados los cambios, se integraron en la rama main:
`feature/page-object-model`, `feature/datos-login`, `feature/capturas-reporte`, `fix/espera-checkout`, `feature/pruebas-api`, `docs/readme-final`.