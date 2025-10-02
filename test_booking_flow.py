"""
test_booking_flow.py
--------------------
Prueba automatizada con el siguiente flujo:
1. Abre la página Practice Form
2. Llena todos los campos necesarios
3. Envía el formulario
4. Valida que el modal de confirmación aparezca
"""

import time
from booking_page import BookingPage
from selenium.webdriver.common.by import By


def test_submit_practice_form(driver):
    # Función para crear la instancia de la página y abrirla
    booking = BookingPage(driver)
    booking.open()

    # Completar el formulario con datos de prueba
    booking.fill_form(
        name="Julian",
        last_name="Sotelo",
        email="julian@test.com",
        phone="3111111111",
        address="123 QA Street"
    )

    #Enviar el formulario
    booking.submit_form()

    #Verificar que el modal de confirmación contenga el texto esperado
    modal_title = driver.find_element(By.ID, "example-modal-sizes-title-lg").text
    assert "Thanks for submitting the form" in modal_title

    #Esperar para ver el resultado antes de cerrar
    time.sleep(3)
