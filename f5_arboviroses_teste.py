"""Script que automatiza o processo de download de dados de dengue no SINAN."""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import time

# Caminho do chromedriver
#https://googlechromelabs.github.io/chrome-for-testing/
caminho_driver = r'/home/lucasflorindo/chromedriver.exe'

# Configuração do navegador
chrome_options = Options()
chrome_options.add_argument("--start-maximized")

time.sleep(5)

# Iniciar driver
service = Service(caminho_driver)
driver = webdriver.Chrome(service=service, options=chrome_options)
time.sleep(5)

# Acessar página
driver.get("https://sinan.saude.gov.br/sinan/login/login.jsf")
time.sleep(5)


# 1. Login
driver.find_element(By.XPATH, '//*[@id="form:username"]').send_keys('lucas.ferreira@sesma')
driver.find_element(By.XPATH, '//*[@id="form:password"]').send_keys('lucas19')
driver.find_element(By.XPATH, '//*[@id="form"]/fieldset/div[4]/input').click()
time.sleep(4)