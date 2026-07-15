import pytest
from src.pages.base_page import BasePage
from src.utils.config import Config

@pytest.mark.ui
def test_example_homepage(page):
    base_page = BasePage(page)
    # Using python.org or similar stable page for illustration/testing
    base_page.navigate("https://www.python.org")
    base_page.wait_for_load_state("load")
    assert "Python" in page.title()
