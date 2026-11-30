import json
import os

from selenium.common import TimeoutException
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.color import Color
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    endpoint = ""
    SUPPORTED_LOCALES = ["de", "el", "en", "es", "fr", "nl", "tr"]
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)
        self.base_url = os.getenv("BASE_URL")

    def load(self, *args):
        full_url = f"{self.base_url}{self.endpoint}"
        try:
            self.driver.get(full_url)
            self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        except TimeoutException:
            print("Page failed to load within the timeout period.")
        return self

    def reload(self):
        self.driver.refresh()

    def get_expected_page_url(self):
        return f"{self.base_url}{self.endpoint}"

    def get_current_url(self) -> str:
        return self.driver.current_url

    def is_user_on_expected_page(self):
        try:
            self.wait.until(EC.url_to_be(self.get_expected_page_url()))
            self.wait_for_page_stability()
            return True
        except TimeoutException:
            return False

    def get_page_title(self):
        page_title = self.driver.title
        return page_title

    def set_compare_ids_session_storage(self, ids_list):
        self.set_item_in_session_storage('compare_ids', json.dumps(ids_list))

    def locate_element(self, locator: tuple[str,str]) -> WebElement:
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            raise AssertionError(f"Element {locator}couldn't be located within configured timeout")

    def locate_multiple_elements(self, locator: tuple[str,str]) -> list[WebElement]:
        try:
            return self.wait.until(EC.presence_of_all_elements_located(locator))
        except TimeoutException:
            raise AssertionError(f"Elements {locator} couldn't be located within configured timeout")

    def click_by_locator(self, locator: tuple[str, str]):
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        return self

    def click_by_web_element(self, element: WebElement):
        self.wait.until(EC.element_to_be_clickable(element)).click()
        return self

    def fill_field(self, locator: tuple[str,str], text: str):
        self.locate_element(locator).send_keys(text)
        return self

    def clear_field(self, locator: tuple[str,str]):
        field_to_clear = self.locate_element(locator)
        field_to_clear.clear()
        return self


    def get_hex_color_of_element(self, css_property: str, locator: tuple[str,str] = None,
                                 element: WebElement = None) -> str | None:
        if locator is not None:
            target_element = self.locate_element(locator)
            rgba_value = target_element.value_of_css_property(css_property)
            return Color.from_string(rgba_value).hex
        if element is not None:
            rgba_value = element.value_of_css_property(css_property)
            return Color.from_string(rgba_value).hex

        return None

    def wait_for_element_visibility(self, locator: tuple[str,str]):
        self.wait.until(EC.visibility_of_element_located(locator))
        return self

    def wait_for_text_presence(self, locator: tuple[str,str]):
        self.wait_for_element_visibility(locator)
        self.wait.until_not(EC.text_to_be_present_in_element(locator, ""))
        return self

    def wait_for_page_stability(self, timeout: float = 5.0):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
            if isinstance(driver, WebDriver) else False
        )
        return self

    def is_element_visible(self, locator: tuple[str,str]):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_element_not_visible(self, locator: tuple[str,str]):
        try:
            self.wait.until_not(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def get_attribute(self, attribute: str, locator: tuple[str,str]):
        element = self.locate_element(locator)
        return element.get_attribute(attribute)

    # --- SESSION STORAGE HELPERS ---

    def set_item_in_session_storage(self, key, value):
        self.driver.execute_script(f"window.sessionStorage.setItem('{key}', '{value}')")

    def get_item_from_session_storage(self, key: str):
        value = self.driver.execute_script(f"return window.sessionStorage.getItem('{key}');")
        return value
