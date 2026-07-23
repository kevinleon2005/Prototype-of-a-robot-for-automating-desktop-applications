import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="session")
def driver():
    opts = Options()
    # ↑ Añade también flags de nitidez si quieres (ver Tarea B)
    opts.add_argument("--window-size=1920,1080")
    opts.add_argument("--force-device-scale-factor=2")
    opts.add_argument("--high-dpi-support=2")
    drv = webdriver.Chrome(options=opts)
    yield drv
    drv.quit()