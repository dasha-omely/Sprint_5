from locators import ENTER_BUTTON, EMAIL_INPUT, PASSWORD_INPUT, LOGIN_BUTTON, USER_NAME, USER_AVATAR, POST_AD_BUTTON
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestLogin:
    def test_login_user(self, driver, registrated_user):
        email, password = registrated_user

        driver.find_element(*ENTER_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(LOGIN_BUTTON))

        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.text_to_be_present_in_element(USER_NAME, "User."))

        assert driver.current_url == "https://qa-desk.education-services.ru/login"
        
        name_of_user = driver.find_element(*USER_NAME).text
        assert name_of_user == "User."

        avatar = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_AVATAR))
        assert avatar.is_displayed(), "Аватар пользователя не отображается"

        post_ad_button = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(POST_AD_BUTTON))
        assert post_ad_button.is_displayed(), "Кнопка «Разместить объявление» не отображается"
