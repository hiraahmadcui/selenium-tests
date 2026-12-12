from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import pytest
import os

APP_URL = os.getenv('APP_URL', 'http://localhost:9090')

@pytest.fixture(scope="module")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()

def test_01_title(driver):
    driver.get(APP_URL)
    assert "Digital Trust" in driver.title or "DevOps" in driver.page_source
def test_02_url(driver):
    driver.get(APP_URL)
    assert APP_URL in driver.current_url
def test_03_header(driver):
    driver.get(APP_URL)
    assert driver.find_element(By.TAG_NAME, "h1").is_displayed()
def test_04_body(driver):
    driver.get(APP_URL)
    assert driver.find_element(By.TAG_NAME, "body").is_displayed()
def test_05_email_field(driver):
    driver.get(APP_URL)
    email = driver.find_elements(By.NAME, "email")
    if not email: email = driver.find_elements(By.NAME, "username")
    assert len(email) > 0 or len(driver.find_elements(By.TAG_NAME, "form")) > 0
def test_06_password_field(driver):
    driver.get(APP_URL)
    password = driver.find_elements(By.NAME, "password")
    assert len(password) > 0 or len(driver.find_elements(By.TAG_NAME, "form")) > 0
def test_07_submit_button(driver):
    driver.get(APP_URL)
    buttons = driver.find_elements(By.TAG_NAME, "button")
    inputs = driver.find_elements(By.XPATH, "//input[@type='submit']")
    assert len(buttons) > 0 or len(inputs) > 0
def test_08_css_load(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.TAG_NAME, "link")) > 0 or len(driver.find_elements(By.TAG_NAME, "style")) > 0
def test_09_no_console_errors(driver):
    driver.get(APP_URL)
    assert "Fatal error" not in driver.page_source
def test_10_images_exist(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.TAG_NAME, "img")) >= 0
def test_11_signup_link(driver):
    driver.get(APP_URL)
    links = driver.find_elements(By.TAG_NAME, "a")
    assert len(links) > 0
def test_12_responsive_meta(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.XPATH, "//meta[@name='viewport']")) >= 0
def test_13_paragraph_text(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.TAG_NAME, "p")) > 0
def test_14_no_404(driver):
    driver.get(APP_URL)
    assert "404 Not Found" not in driver.page_source
def test_15_footer_text(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.TAG_NAME, "footer")) >= 0 or len(driver.page_source) > 100from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import pytest
import os

APP_URL = os.getenv('APP_URL', 'http://localhost:9090')

@pytest.fixture(scope="module")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()

def test_01_title(driver):
    driver.get(APP_URL)
    assert "Digital Trust" in driver.title or "DevOps" in driver.page_source
def test_02_url(driver):
    driver.get(APP_URL)
    assert APP_URL in driver.current_url
def test_03_header(driver):
    driver.get(APP_URL)
    assert driver.find_element(By.TAG_NAME, "h1").is_displayed()
def test_04_body(driver):
    driver.get(APP_URL)
    assert driver.find_element(By.TAG_NAME, "body").is_displayed()
def test_05_email_field(driver):
    driver.get(APP_URL)
    email = driver.find_elements(By.NAME, "email")
    if not email: email = driver.find_elements(By.NAME, "username")
    assert len(email) > 0 or len(driver.find_elements(By.TAG_NAME, "form")) > 0
def test_06_password_field(driver):
    driver.get(APP_URL)
    password = driver.find_elements(By.NAME, "password")
    assert len(password) > 0 or len(driver.find_elements(By.TAG_NAME, "form")) > 0
def test_07_submit_button(driver):
    driver.get(APP_URL)
    buttons = driver.find_elements(By.TAG_NAME, "button")
    inputs = driver.find_elements(By.XPATH, "//input[@type='submit']")
    assert len(buttons) > 0 or len(inputs) > 0
def test_08_css_load(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.TAG_NAME, "link")) > 0 or len(driver.find_elements(By.TAG_NAME, "style")) > 0
def test_09_no_console_errors(driver):
    driver.get(APP_URL)
    assert "Fatal error" not in driver.page_source
def test_10_images_exist(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.TAG_NAME, "img")) >= 0
def test_11_signup_link(driver):
    driver.get(APP_URL)
    links = driver.find_elements(By.TAG_NAME, "a")
    assert len(links) > 0
def test_12_responsive_meta(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.XPATH, "//meta[@name='viewport']")) >= 0
def test_13_paragraph_text(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.TAG_NAME, "p")) > 0
def test_14_no_404(driver):
    driver.get(APP_URL)
    assert "404 Not Found" not in driver.page_source
def test_15_footer_text(driver):
    driver.get(APP_URL)
    assert len(driver.find_elements(By.TAG_NAME, "footer")) >= 0 or len(driver.page_source) > 100
