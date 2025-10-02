"""
booking_page.py
---------------
Page Object Model (POM) para la página "Practice Form" de DemoQA.
Define:
- Localizadores (selectores de elementos)
- Métodos para interactuar con la página (abrir, llenar formulario, enviar)
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


class BookingPage:
    # URL de la página a automatizar
    URL = "https://demoqa.com/automation-practice-form"

    # ----- Localizadores -----
    #Campos de texto
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "userEmail")
    MOBILE = (By.ID, "userNumber")
    ADDRESS = (By.ID, "currentAddress")

    #Opciones de selección
    SUBJECTS = (By.ID, "subjectsInput")
    HOBBY_SPORTS = (By.XPATH, "//label[text()='Sports']")
    GENDER_MALE = (By.XPATH, "//label[text()='Male']")
    STATE = (By.ID, "react-select-3-input")  # input de autocompletar
    CITY = (By.ID, "react-select-4-input")
    SUBMIT_BTN = (By.ID, "submit")

    # ----- Constructor -----
    """
        Constructor de la página.
        Recibe el driver para poder interactuar con los elementos.
    """
    def __init__(self, driver):
        self.driver = driver

    # Abrir la página del formulario
    def open(self):
        self.driver.get(self.URL)

    # Llenar los campos del formulario
    """
       Completar los campos del formulario.
       Incluye scroll y clicks vía JavaScript para evitar que
       anuncios u overlays bloqueen los elementos.
    """
    def fill_form(self, name, last_name, email, phone, address):
        self.driver.find_element(*self.FIRST_NAME).send_keys(name)
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.EMAIL).send_keys(email)

        # Seleccionar género
        self.driver.find_element(*self.GENDER_MALE).click()

        # Número de teléfono
        self.driver.find_element(*self.MOBILE).send_keys(phone)

        # Hobbies: usar scroll + JS click para evitar bloqueo por anuncios
        hobby = self.driver.find_element(*self.HOBBY_SPORTS)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", hobby)
        self.driver.execute_script("arguments[0].click();", hobby)

        # Dirección
        self.driver.find_element(*self.ADDRESS).send_keys(address)

        # Añadir materia
        subj = self.driver.find_element(*self.SUBJECTS)
        subj.send_keys("Maths")
        subj.send_keys(Keys.ENTER)

        # Seleccionar estado
        state = self.driver.find_element(*self.STATE)
        state.send_keys("NCR")
        state.send_keys(Keys.ENTER)

        # Seleccionar Ciudad
        city = self.driver.find_element(*self.CITY)
        city.send_keys("Delhi")
        city.send_keys(Keys.ENTER)

    # Enviar el formulario
    """
    Enviar el formulario.
    Usa JavaScript click para evitar que banners bloqueen el botón.
    """
    def submit_form(self):
        submit_btn = self.driver.find_element(*self.SUBMIT_BTN)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
        self.driver.execute_script("arguments[0].click();", submit_btn)
    #Paura corta para visualizar el modal de confirmación
        time.sleep(2)
