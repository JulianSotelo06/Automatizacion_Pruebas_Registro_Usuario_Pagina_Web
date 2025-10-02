from selenium.webdriver.common.by import By


class HomePage:
    URL = "https://demoqa.com/"
    BOOKING_LINK = (By.LINK_TEXT, "Forms") #Enlace a la sección de formularios

    def _init_(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def go_to_booking(self):
        self.driver.find_element(*self.BOOKING_LINK).click()