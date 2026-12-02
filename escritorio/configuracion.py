# Configuración de la aplicación de escritorio: la dirección de la API.
# Se puede cambiar con la variable de entorno MQUEEN_API.
import os

URL_API = os.environ.get("MQUEEN_API", "http://localhost:8000/api")
