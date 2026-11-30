from fixtures.pages_fixtures import profile_page
from utils import api_utils

# TODO - to rewrite with a non-api user, also to refactor, also to use a fresh user cause shared env
def test_state_change(profile_page, authenticated_user):
    profile = api_utils.Profile()

    profile_page.load()
    profile_page.input_state("TEST")
    profile_page.update_profile()

    profile_data = profile.get_me()
    state = profile_data.get("address", {}).get("state")
    assert state == "TEST"
