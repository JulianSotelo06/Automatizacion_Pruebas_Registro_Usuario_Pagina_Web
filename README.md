# 🧪 Selenium Practice Form Automation

Este proyecto automatiza el flujo completo de llenado y envío del  
**Practice Form** de la página de práctica: [DemoQA](https://demoqa.com/automation-practice-form); utiliza herramientas como **Python, Selenium y Pytest** bajo el patrón **Page Object Model (POM)**;

Es un ejemplo práctico para portafolio de un **QA Automation Trainee/Junior**,  
mostrando buenas prácticas, organización del código y uso de reportes.

---

## ✨ Características

- ✅ **Page Object Model (POM)**: separación clara entre localizadores, acciones y pruebas.  
- ✅ **Pytest + Fixtures**: fácil de ejecutar y mantener.  
- ✅ **webdriver-manager**: descarga automática de ChromeDriver.  
- ✅ **Bypass de anuncios**: uso de scroll + JavaScript click para evitar overlays.
- ✅ **Código comentado** en cada archivo para facilitar la comprensión.

---

## 🗂️ Estructura del Proyecto

### 📂 `pages/`
Contiene los **Page Objects** que representan cada página de la aplicación.  
Separamos los selectores y acciones aquí para que las pruebas sean más limpias y fáciles de mantener.

- **`booking_page.py`**  
  - Define los localizadores del formulario (inputs, botones, selectores).  
  - Contiene métodos como:
    - `open()` → abre la página.  
    - `fill_form()` → llena todos los campos del formulario.  
    - `submit_form()` → envía el formulario (usando JavaScript para evitar anuncios que bloquean el botón).  

---

### 📂 `tests/`
Contiene los **casos de prueba** escritos con **Pytest**.

- **`test_booking_flow.py`**  
  - Caso de prueba principal que:  
    1. Abre la página.  
    2. Llena el formulario con datos de prueba.  
    3. Envía el formulario.  
    4. Verifica que el modal de confirmación aparece.  

---

### 📂 `utils/`
Funciones de soporte reutilizables.

- **`driver_factory.py`**  
  - Crea y devuelve el driver de Selenium.  
  - Usa `webdriver-manager` para descargar ChromeDriver automáticamente.  
  - Configura Chrome para abrirse maximizado.  

---

### 📄 `conftest.py`
Archivo especial de **Pytest** donde definimos fixtures.  
- Crea y cierra el navegador automáticamente antes y después de cada test.  
- Permite que las pruebas reciban el objeto `driver` sin repetir código.  

---

### 📄 `requirements.txt`
Lista de dependencias necesarias para ejecutar el proyecto.  
Incluye `selenium`, `pytest`, `webdriver-manager` y `pytest-html`.

---

### 📄 `README.md`
Este documento que estás leyendo 😎.  
Explica el objetivo del proyecto, cómo instalarlo, ejecutarlo y la descripción de cada archivo.

---

## 🔧 Requisitos

- Python **3.10+**  
- Google Chrome (última versión)  
- ChromeDriver (se instala automáticamente con webdriver-manager)  

Dependencias de Python (requirements.txt):
```text
selenium==4.24.0
pytest==8.3.2
webdriver-manager==4.0.2

