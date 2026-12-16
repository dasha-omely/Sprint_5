from locators import ENTER_BUTTON, USER_NAME, USER_AVATAR, POST_AD_BUTTON, EXIT_BUTTON
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestLogout:
    def test_logout_user(self, driver, login_user):

        driver.find_element(*EXIT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((ENTER_BUTTON)))

        assert driver.current_url == "https://qa-desk.education-services.ru/"

        post_ad_button = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(POST_AD_BUTTON))
        assert post_ad_button.is_displayed(), "Кнопка «Разместить объявление» не отображается"

        enter_button = driver.find_element(*ENTER_BUTTON)
        assert enter_button.is_displayed(), "Кнопка «Вход и Регистрация» не отображается"
        
        assert WebDriverWait(driver, 10).until(expected_conditions.invisibility_of_element_located(USER_NAME)), "Имя пользователя отображается"

        assert WebDriverWait(driver, 10).until(expected_conditions.invisibility_of_element_located(USER_AVATAR)), "Аватар пользователя отображается"
