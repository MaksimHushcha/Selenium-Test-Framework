from enum import Enum, auto
from dataclasses import dataclass

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage
from locators import profile_page_locators as loc
from dotenv import load_dotenv

load_dotenv()

class ProfileFields(Enum):
    first_name = auto()
    last_name = auto()
    date_of_birth = auto()
    country = auto()
    postal_code = auto()
    house_number = auto()
    street_address = auto()
    city = auto()
    state = auto()
    phone_number = auto()
    email = auto()
    password = auto()

@dataclass
class ProfileFormData:
    first_name: str
    last_name: str
    date_of_birth: str
    country: None
    postal_code: str
    house_number: int
    street_address: str
    city: str
    state: str
    phone_number: str
    email: str
    password: str

class Profile(BasePage):
    endpoint = "account/profile"

    def wait_for_page_stability(self, timeout: float = 5.0):
        def _wait_for_email_field(_driver: WebDriver):
            element = self.locate_element(loc.EMAIL_ADDRESS)
            value = (element.get_property("value") or "").strip()
            return value if value else False
        WebDriverWait(self.driver, timeout).until(_wait_for_email_field)
        return self

    def input_first_name(self, first_name: str):
        self.fill_field(loc.FIRST_NAME_LOCATOR, first_name)
        return self

    def input_last_name(self, last_name: str):
        self.fill_field(loc.LAST_NAME_LOCATOR, last_name)
        return self

    def input_date_of_birth(self, dob: str):
        self.fill_field(loc.DOB_LOCATOR, dob)
        return self

    def get_password_strength(self) -> str:
        locator = self.locate_element(loc.PASSWORD_STRENGTH_FILL)
        classes = locator.get_attribute("class")
        _, _, fill_class = classes.partition(" ")
        return fill_class

    def input_country(self, country) -> str:
        self.fill_field(loc.COUNTRY_LOCATOR, country)

    def input_postal_code(self, postal_code: str):
        self.fill_field(loc.POSTAL_CODE_LOCATOR, postal_code)
        return self

    def input_house_number(self, house_number: str):
        self.fill_field(loc.HOUSE_NUMBER_LOCATOR, house_number)
        return self

    def input_street_address(self, street_address: str):
        self.fill_field(loc.STREET_FIELD_LOCATOR, street_address)
        return self

    def input_city(self, city: str):
        self.fill_field(loc.CITY_LOCATOR, city)
        return self

    def input_state(self, state: str):
        self.wait_for_page_stability()
        self.clear_field(loc.STATE_LOCATOR).fill_field(loc.STATE_LOCATOR, state)
        return self

    def input_phone_number(self, phone_number: str):
        self.fill_field(loc.PHONE_LOCATOR, phone_number)
        return self

    def input_email(self, email: str):
        self.fill_field(loc.EMAIL_ADDRESS, email)
        return self

    def input_password(self, password: str):
        self.fill_field(loc.PASSWORD_LOCATOR, password)
        return self

    def input_new_password(self, new_password: str):
        self.fill_field(loc.NEW_PASSWORD_LOCATOR, new_password)
        return self

    def input_confirm_new_password(self, confirm_new_password: str):
        self.fill_field(loc.NEW_PASSWORD_CONFIRM_LOCATOR, confirm_new_password)
        return self

    def submit_password_change(self):
        self.click_by_locator(loc.SUBMIT_PASSWORD_CHANGE)

    def get_password_confirmation_notification(self):
        return self.locate_element(loc.ALERT_SUCCESS).text


    def update_profile(self):
        self.click_by_locator(loc.UPDATE_PROFILE_BUTTON)
        return self

    def get_field_error_text(self, error_field: ProfileFields) -> str:
        locators = {
            ProfileFields.first_name: loc.FIRST_NAME_ERROR_LOCATOR,
            ProfileFields.last_name: loc.LAST_NAME_ERROR_LOCATOR,
            ProfileFields.date_of_birth: loc.DOB_ERROR_LOCATOR,
            ProfileFields.country: loc.COUNTRY_ERROR_LOCATOR,
            ProfileFields.postal_code: loc.POSTAL_CODE_ERROR_LOCATOR,
            ProfileFields.house_number: loc.HOUSE_NUMBER_ERROR_LOCATOR,
            ProfileFields.street_address: loc.STREET_ERROR_LOCATOR,
            ProfileFields.city: loc.CITY_ERROR_LOCATOR,
            ProfileFields.state: loc.STATE_ERROR_LOCATOR,
            ProfileFields.phone_number: loc.PHONE_ERROR_LOCATOR,
            ProfileFields.email: loc.EMAIL_ERROR_LOCATOR,
            ProfileFields.password: loc.PASSWORD_ERROR_LOCATOR
        }
        locator = locators.get(error_field)
        return self.locate_element(locator).text

class LoginPage(BasePage):
    endpoint = "account"

