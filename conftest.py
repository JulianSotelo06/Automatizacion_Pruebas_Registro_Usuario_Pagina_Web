"""
conftest.py
-----------
Archivo especial de pytest para definir fixtures (configuraciones comunes).
Aquí se inicializa y cierra el navegador antes y después de cada prueba.
"""

import pytest
from driver_factory import create_driver

@pytest.fixture
def driver():
    #Crear el navegador antes de la prueba
    driver = create_driver()
    yield driver #Entregar el driver a la prueba
    #Cerrar el navegador después de la prueba
    driver.quit()