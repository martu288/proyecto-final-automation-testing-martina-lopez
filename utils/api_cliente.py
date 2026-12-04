import logging
import requests

# URL base de la API pública de prueba
BASE_URL = "https://jsonplaceholder.typicode.com"


def get(endpoint):
    # Hacer una petición GET y registrar el resultado en el log
    url = f"{BASE_URL}{endpoint}"
    logging.info(f"GET {url}")
    respuesta = requests.get(url, timeout=10)
    logging.info(f"Respuesta: {respuesta.status_code}")
    return respuesta


def post(endpoint, datos):
    # Hacer una petición POST enviando datos en formato JSON
    url = f"{BASE_URL}{endpoint}"
    logging.info(f"POST {url} con datos {datos}")
    respuesta = requests.post(url, json=datos, timeout=10)
    logging.info(f"Respuesta: {respuesta.status_code}")
    return respuesta


def delete(endpoint):
    # Hacer una petición DELETE
    url = f"{BASE_URL}{endpoint}"
    logging.info(f"DELETE {url}")
    respuesta = requests.delete(url, timeout=10)
    logging.info(f"Respuesta: {respuesta.status_code}")
    return respuesta