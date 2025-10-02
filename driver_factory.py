"""
driver_factory.py
-----------------
Crea y devuelve una instancia del navegador (driver) lista para usar.
Utiliza webdriver-manager para descargar el ChromeDriver automáticamente.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def create_driver():
    #Opciones de configuración del navegador
    options = webdriver.ChromeOptions()
    #Abrir ventana maximizada
    options.add_argument("--start-maximized")

    #Crear el driver de Chrome con webdriver-manager
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()),
                              options=options)
    return driver