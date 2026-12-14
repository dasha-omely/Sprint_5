import pytest
from selenium import webdriver
from data import NEW_PASSWORD
from locators import ENTER_BUTTON, NO_ACCOUNT_BUTTON, EMAIL_INPUT, PASSWORD_INPUT, SUBMIT_PASSWORD_INPUT, CREATE_ACCOUNT_BUTTON, USER_NAME, EXIT_BUTTON, LOGIN_BUTTON
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import random

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    yield browser
    browser.quit()

@pytest.fixture
def registrated_user(driver):
    email = f"dasha{random.randint(100, 9999)}@gmail.com"
    
    driver.get("https://qa-desk.education-services.ru/")
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((ENTER_BUTTON)))
    
    driver.find_element(*ENTER_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON))
    driver.find_element(*NO_ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((SUBMIT_PASSWORD_INPUT)))
    
    driver.find_element(*EMAIL_INPUT).send_keys(email)
    driver.find_element(*PASSWORD_INPUT).send_keys(NEW_PASSWORD)
    driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(NEW_PASSWORD)
    driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.text_to_be_present_in_element(USER_NAME, "User."))

    driver.find_element(*EXIT_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((ENTER_BUTTON)))

    return email, NEW_PASSWORD

@pytest.fixture
def login_user(driver, registrated_user):
    email, password = registrated_user

    driver.find_element(*ENTER_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(LOGIN_BUTTON))

    driver.find_element(*EMAIL_INPUT).send_keys(email)
    driver.find_element(*PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.text_to_be_present_in_element(USER_NAME, "User."))
    