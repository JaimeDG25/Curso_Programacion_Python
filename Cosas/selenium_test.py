from selenium import webdriver
from selenium.webdriver.common.by import By
import time
# Iniciar el navegador (Chrome)
driver = webdriver.Chrome()

# Abrir una página web
driver.get("https://www.google.com")

# Buscar el campo de búsqueda y escribir "Selenium"
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium")
search_box.submit()
time.sleep(15)

# Cerrar el navegador
driver.quit()
