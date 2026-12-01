import time
from time import sleep

from fixtures.pages_fixtures import profile_page
from utils import api_utils
from faker import Faker

fake = Faker()


def test_user_can_change_state(profile_page, authenticated_as_random_user):
    _,_, token = authenticated_as_random_user
    profile = api_utils.Profile()
    current_state = profile.get_me(token).get("address", {}).get("state")

    new_state = fake.state()
    while new_state == current_state:
        new_state = fake.state()

    profile_page.load()
    profile_page.input_state(new_state)
    profile_page.update_profile()

    profile_data = profile.get_me(token)
    state = profile_data.get("address", {}).get("state")
    assert state == new_state


def test_user_can_change_password(profile_page, authenticated_as_random_user):
    api_auth = api_utils.AuthManager()
    email,password, _ = authenticated_as_random_user
    new_password = fake.password()

    profile_page.load().input_password(password)
    profile_page.input_new_password(new_password)
    profile_page.input_confirm_new_password(new_password)
    profile_page.submit_password_change()

    assert profile_page.get_password_confirmation_notification() == "Your password is successfully updated!"

    login_new_pass = None
    deadline = time.monotonic() + 5.0
    while time.monotonic() < deadline:
        login_new_pass = api_auth.login(email,new_password)
        if login_new_pass.status_code == 200:
            break
        time.sleep(0.2)

    assert login_new_pass.status_code == 200, \
        "User couldn't login with new password withing 5 seconds"
    assert api_auth.login(email,password).status_code == 401,\
        "User was able to login with previous password"
