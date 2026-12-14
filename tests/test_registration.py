from locators import ENTER_BUTTON, NO_ACCOUNT_BUTTON, EMAIL_INPUT, PASSWORD_INPUT, SUBMIT_PASSWORD_INPUT, CREATE_ACCOUNT_BUTTON, USER_NAME, USER_AVATAR, POST_AD_BUTTON, EMAIL_ERROR, EMAIL_CONTAINER, PASSWORD_CONTAINER, SUBMIT_PASSWORD_CONTAINER
from data import NEW_EMAIL, NEW_PASSWORD, INVALID_EMAIL, RED
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestRegistration:
    def test_registration(self, driver):
        driver.get("https://qa-desk.education-services.ru/")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((ENTER_BUTTON)))

        driver.find_element(*ENTER_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((SUBMIT_PASSWORD_INPUT)))

        driver.find_element(*EMAIL_INPUT).send_keys(NEW_EMAIL)
        driver.find_element(*PASSWORD_INPUT).send_keys(NEW_PASSWORD)
        driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(NEW_PASSWORD)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.text_to_be_present_in_element(USER_NAME, "User."))

        assert driver.current_url == "https://qa-desk.education-services.ru/regiatration"
        
        name_of_user = driver.find_element(*USER_NAME).text
        assert name_of_user == "User."

        avatar = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_AVATAR))
        assert avatar.is_displayed(), "Аватар пользователя не отображается"

        post_ad_button = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(POST_AD_BUTTON))
        assert post_ad_button.is_displayed(), "Кнопка «Разместить объявление» не отображается"

    def test_registration_bad_mask(self, driver):
        driver.get("https://qa-desk.education-services.ru/")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((ENTER_BUTTON)))

        driver.find_element(*ENTER_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((SUBMIT_PASSWORD_INPUT)))

        driver.find_element(*EMAIL_INPUT).send_keys(INVALID_EMAIL)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

        error = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(EMAIL_ERROR))
        assert error.text == "Ошибка"

        email = driver.find_element(*EMAIL_CONTAINER)
        assert email.value_of_css_property("border-color") == RED

        password = driver.find_element(*PASSWORD_CONTAINER)
        assert password.value_of_css_property("border-color") == RED

        submit_password = driver.find_element(*SUBMIT_PASSWORD_CONTAINER)
        assert submit_password.value_of_css_property("border-color") == RED

    def test_registration_not_new_user(self, driver, registrated_user):
        email, password = registrated_user

        driver.find_element(*ENTER_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((SUBMIT_PASSWORD_INPUT)))

        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys(password)
        driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        error = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(EMAIL_ERROR))
        assert error.text == "Ошибка"
        
        email = driver.find_element(*EMAIL_CONTAINER)
        assert email.value_of_css_property("border-color") == RED
        
        password = driver.find_element(*PASSWORD_CONTAINER)
        assert password.value_of_css_property("border-color") == RED
        
        submit_password = driver.find_element(*SUBMIT_PASSWORD_CONTAINER)
        assert submit_password.value_of_css_property("border-color") == RED
