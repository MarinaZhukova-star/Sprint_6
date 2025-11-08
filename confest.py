import pytest
from selenium import webdriver
from url import SCOOTER_ORDER_URL


@pytest.fixture()
def firefox_driver():
    driver = webdriver.Firefox()
    driver.get(SCOOTER_ORDER_URL)
    driver.quit()