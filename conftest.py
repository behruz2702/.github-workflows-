import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver(request):
    options = Options()
    if os.getenv("CI"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(3)
    yield driver
    driver.quit()


def pytest_runtest_makereport(item, call):
    if call.when != "call" or call.excinfo is None:
        return
    driver = item.funcargs.get("driver")
    if driver is None:
        return
    screenshots = Path("screenshots")
    screenshots.mkdir(exist_ok=True)
    safe_name = item.nodeid.replace("/", "_").replace("::", "_").replace("\\", "_")
    driver.save_screenshot(str(screenshots / f"{safe_name}.png"))
