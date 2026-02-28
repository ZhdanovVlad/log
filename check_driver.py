import subprocess
import os
from selenium import webdriver
from selenium.webdriver.edge.service import Service

# Проверка существования файла драйвера
driver_path = 'c:\\Users\\влад\\Desktop\\kt4\\chromedriver-win64\\chromedriver.exe'
print(f"Проверка существования файла драйвера: {driver_path}")
print(f"Файл существует: {os.path.exists(driver_path)}")

if os.path.exists(driver_path):
    print(f"Размер файла: {os.path.getsize(driver_path)} байт")
    
    # Попытка запустить драйвер напрямую
    print("\nПопытка запустить chromedriver напрямую...")
    try:
        result = subprocess.run([driver_path, "--version"], capture_output=True, text=True, timeout=10)
        print(f"Код возврата: {result.returncode}")
        print(f"Вывод: {result.stdout}")
        print(f"Ошибки: {result.stderr}")
    except Exception as e:
        print(f"Исключение при запуске: {e}")
else:
    print("Файл драйвера не найден!")