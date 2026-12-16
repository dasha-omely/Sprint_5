from locators import POST_AD_BUTTON, PRODUCT_NAME, PRODUCT_DESCRIPTION, PRODUCT_PRICE, RADIO_BUTTON_BY, PUBLISH_BUTTON, DROP_DOWN_BUTTON_TYPE, BOOK_BUTTON, DROP_DOWN_BUTTON_CITY, CITY_BUTTON, AD_CARD, USER_AVATAR, AD_PRICE, AD_TITLE, AUTH_MODAL_TITLE
from data import NEW_PRODUCT_NAME, NEW_PRODUCT_DESCRIPTION, NEW_PRODUCT_PRICE
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class TestCreateAd:
    def test_create_ad_user_not_authorized(self, driver):
        driver.get("https://qa-desk.education-services.ru/")
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable((POST_AD_BUTTON))).click()

        title = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AUTH_MODAL_TITLE))
        assert title.text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_user_authorized(self, driver, login_user):
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable((POST_AD_BUTTON))).click()

        element = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(PUBLISH_BUTTON))
        driver.execute_script("arguments[0].scrollIntoView();", element)

        driver.find_element(*PRODUCT_NAME).send_keys(NEW_PRODUCT_NAME)
        driver.find_element(*PRODUCT_DESCRIPTION).send_keys(NEW_PRODUCT_DESCRIPTION)
        driver.find_element(*PRODUCT_PRICE).send_keys(NEW_PRODUCT_PRICE)
        driver.find_element(*RADIO_BUTTON_BY).click()
        driver.find_element(*DROP_DOWN_BUTTON_TYPE).click()
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(BOOK_BUTTON)).click()
        driver.find_element(*DROP_DOWN_BUTTON_CITY).click()
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(CITY_BUTTON)).click()

        driver.find_element(*PUBLISH_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.invisibility_of_element_located(PUBLISH_BUTTON))

        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(USER_AVATAR)).click()

        ad_card = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AD_CARD))
        driver.execute_script("arguments[0].scrollIntoView();", ad_card)

        assert ad_card.is_displayed(), "Карточка объявления не отображается"

        title = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AD_TITLE))
        assert title.text == NEW_PRODUCT_NAME

        price = driver.find_element(*AD_PRICE)
        assert  price.text == f"{NEW_PRODUCT_PRICE} ₽"
