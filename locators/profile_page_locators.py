from selenium.webdriver.common.by import By

# this locator is identical with component locator, but uses different source
CLEAR_COMPARISON_BUTTON = (By.CSS_SELECTOR, "[data-test=clear-comparison]")
SHOW_DIFFERENT_ONLY_CHECKBOX = (By.CSS_SELECTOR, "[data-test=show-differences]")
REMOVE_FROM_COMPARISON_BUTTON = (By.CSS_SELECTOR, "[data-test=remove-product]")


# these locators are similar to registration page:
FIRST_NAME_LOCATOR = (By.CSS_SELECTOR, "[data-test=first-name]")
LAST_NAME_LOCATOR = (By.CSS_SELECTOR, "[data-test=last-name]")
DOB_LOCATOR = (By.CSS_SELECTOR, "[data-test=dob]")
COUNTRY_LOCATOR = (By.CSS_SELECTOR, "[data-test=country]")
POSTAL_CODE_LOCATOR = (By.CSS_SELECTOR, "[data-test=postal_code]")
HOUSE_NUMBER_LOCATOR = (By.CSS_SELECTOR, "[data-test=house_number]")
STREET_FIELD_LOCATOR = (By.CSS_SELECTOR, "[data-test=street]")
CITY_LOCATOR = (By.CSS_SELECTOR, "[data-test=city]")
STATE_LOCATOR = (By.CSS_SELECTOR, "[data-test=state]")
PHONE_LOCATOR = (By.CSS_SELECTOR, "[data-test=phone]")
EMAIL_ADDRESS = (By.CSS_SELECTOR, "[data-test=email]")

UPDATE_PROFILE_BUTTON = (By.CSS_SELECTOR, "[data-test=update-profile-submit]")


PASSWORD_LOCATOR = (By.CSS_SELECTOR, "[data-test=current-password]")
NEW_PASSWORD_LOCATOR = (By.CSS_SELECTOR, "[data-test=new-password]")
NEW_PASSWORD_CONFIRM_LOCATOR = (By.CSS_SELECTOR, "[data-test=new-password-confirm]")
SHOW_PASSWORD = (By.CLASS_NAME, "btn-outline-secondary")
SUBMIT_PASSWORD_CHANGE = (By.CSS_SELECTOR, "[data-test=change-password-submit]")
PASSWORD_STRENGTH_LOCATOR = (By.CLASS_NAME, "strength-bar")
PASSWORD_STRENGTH_FILL = (By.CLASS_NAME, "fill")
ALERT_SUCCESS = (By.CLASS_NAME, "alert-success")

# ASSUMED AS CORRECT, CAUSE EVERYTHING ELSE MIRRORS REGISTRATION
REGISTRATION_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=register-error]")
FIRST_NAME_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=first-name-error]")
LAST_NAME_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=last-name-error]")
DOB_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=dob-error]")
COUNTRY_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=country-error]")
POSTAL_CODE_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=postal_code-error]")
HOUSE_NUMBER_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=house_number-error]")
STREET_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=street-error]")
CITY_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=city-error]")
STATE_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=state-error]")
PHONE_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=phone-error]")
EMAIL_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=email-error]")
PASSWORD_ERROR_LOCATOR = (By.CSS_SELECTOR, "[data-test=password-error]")
