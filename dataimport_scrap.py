from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd

website = 'https://dataimport.com/'
driver = webdriver.Chrome()
driver.get(website)
gaming_world = driver.find_element(By.XPATH, '//*[@id="porto-product-categories-542a9b9fa798a3839ac4657ec3948304"]/div/div/ul/div[1]/div/div[6]/li/a')
gaming_world.click()
teclado_gaming = driver.find_element(By.XPATH, '//*[@id="content"]/div[2]/ul/li[10]/a[2]')
teclado_gaming.click()

altura_actual = driver.execute_script('return document.body.scrollHeight')

while True:
    driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')
    time.sleep(3)

    nueva_altura = driver.execute_script('return document.body.scrollHeight')
    if altura_actual == nueva_altura:
        break
    altura_actual = nueva_altura
data = []
match = driver.find_elements(By.CLASS_NAME, 'product-content')
for producto in match:
    try:
        nombre = producto.find_element(By.CLASS_NAME, 'product-loop-title').text.strip()
    except:
        nombre = ''
    try:
        precio = producto.find_element(By.CLASS_NAME, 'price').text.strip()
    except:
        precio = ''
    try:
        garantia = producto.find_element(By.CLASS_NAME, 'stock').text.strip()
    except:
        garantia = ''
    
    data.append({
        'nombre' : nombre,
        'precio' : precio,
        'garantia' : garantia
    })

df = pd.DataFrame(data)
df.to_csv('teclados_gamers.csv', sep=';', index=False, encoding='utf-8')
