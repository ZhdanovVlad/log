import logging
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('lamoda_purchase_simulation.log', encoding='utf-8')
    ]
)
log = logging.getLogger('Lamoda')

def check_product(url):
    log.info(f"Запуск проверки товара: {url}")
    driver = None
    
    try:
        log.debug("Настройка опций Edge")
        options = Options()
        options.add_argument('--headless=new')
        options.add_argument('--no-sandbox')
        
        log.debug("Указание пути к драйверу Edge")
        driver_path = 'c:\\Users\\влад\\Desktop\\kt4\\chromedriver-win64\\chromedriver.exe'
        service = Service(executable_path=driver_path)
        
        log.debug("Запуск Edge WebDriver")
        driver = webdriver.Edge(service=service, options=options)
        
        log.debug("Загрузка страницы")
        driver.get(url)
        driver.implicitly_wait(10)
        
        log.debug("Анализ страницы")
        page = driver.page_source.lower()
        
        if ("добавить в корзину" in page or "купить" in page) and "нет в наличии" not in page:
            status = "ДОСТУПЕН К ПОКУПКЕ"
            log.info(f"Товар {status}")
        elif "нет в наличии" in page or "закончился" in page:
            status = "НЕТ В НАЛИЧИИ"
            log.warning(f"Товар {status}")
        else:
            status = "СТАТУС НЕИЗВЕСТЕН"
            log.error(f"Статус товара: {status}")
        
        return status
        
    except Exception as e:
        log.critical(f"Критическая ошибка: {e}")
        return "ОШИБКА"
    finally:
        if driver:
            log.debug("Закрытие браузера")
            driver.quit()

if __name__ == "__main__":
    log.info("Запуск скрипта проверки доступности товара на Lamoda.ru (браузер: Microsoft Edge)")
    url = "https://www.lamoda.ru/p/MP002XW12ZVT/"
    result = check_product(url)
    log.info(f"Результат проверки: {result}")
    log.info("Работа скрипта завершена")
    print(f"\nИтоговый результат: {result}")