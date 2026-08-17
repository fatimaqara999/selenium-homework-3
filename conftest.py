import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://anarabbas.com/labs/auto-lab"


@pytest.fixture(scope="function")
def driver():
    """Her test üçün Chrome driver açır, test bitdikdə bağlayır."""
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,800")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.get(BASE_URL)
    driver.implicitly_wait(5)

    yield driver

    driver.quit()
