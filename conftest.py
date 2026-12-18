import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--url",
        default=None,
        help="URL ресурса"
    )

    parser.addoption(
        "--status",
        default=None,
        help="Ответ ресурса"
    )

    parser.addoption(
        "--browser",
        default=None,
        help="Выбор браузера"
    )

@pytest.fixture(scope="session")
def url(pytestconfig):
    return pytestconfig.getoption("--url")

@pytest.fixture(scope="session")
def status(pytestconfig):
    return pytestconfig.getoption("--status")

@pytest.fixture(scope="session")
def browser(pytestconfig):
    browser_type = pytestconfig.getoption("--browser")
    driver = None

    if browser_type == "chrome":
        driver = webdriver.Chrome()
    if browser_type == "firefox":
        driver = webdriver.Firefox()
    if browser_type == "edge":
        driver = webdriver.Edge()

    yield driver

    if driver:
        driver.quit()
