import pytest
from playwright.sync_api import sync_playwright
from src.utils.config import Config
from src.utils.logger import logger

@pytest.fixture(autouse=True)
def log_test_status(request):
    logger.info(f"=== START TEST: {request.node.name} ===")
    yield
    logger.info(f"=== FINISH TEST: {request.node.name} ===")


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser(playwright_instance):
    browser_type = getattr(playwright_instance, Config.BROWSER)
    browser = browser_type.launch(headless=Config.HEADLESS)
    yield browser
    browser.close()

@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    page.close()
    context.close()
