"""
Configuration file for API automation tests.
Contains base URLs and test data for various API endpoints.
"""

# ============================================================================
# BASE URLs
# ============================================================================

BASE_URL = "https://dotesthere.com/api"
HEROKU_BASE_URL = "https://restful-booker.herokuapp.com"
GITHUB_BASE_URL = "https://api.github.com"

# ============================================================================
# TEST DATA - ReqRes API (https://reqres.in)
# ============================================================================

POST_DATA = {
    "email": "ashish@xyz.com",
    "first_name": "Ashish"
}

PUT_DATA = {
    "email": "ashish1@xyz.com",
    "first_name": "Ashish_new"
}

PATCH_DATA = {
    "firstname": "James",
    "lastname": "Brown"
}

# ============================================================================
# TEST DATA - Heroku Booking API
# ============================================================================

TOKEN_GENERATION = {
    "username": "admin",
    "password": "password123"
}

POST_DATA_HEROKU = {
    "firstname": "Jim",
    "lastname": "Brown",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2018-01-01",
        "checkout": "2019-01-01"
    },
    "additionalneeds": "Breakfast"
}

PUT_DATA_HEROKU = {
    "firstname": "James",
    "lastname": "Brown",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2018-01-01",
        "checkout": "2019-01-01"
    },
    "additionalneeds": "Breakfast"
}

# ============================================================================
# BACKWARD COMPATIBILITY (Legacy naming)
# ============================================================================

base_url = BASE_URL
hiroku_app_base_url = HEROKU_BASE_URL
post_data = POST_DATA
put_data = PUT_DATA
patch_data = PATCH_DATA
token_generation = TOKEN_GENERATION
post_data_hiroku = POST_DATA_HEROKU
put_data_hiroku = PUT_DATA_HEROKU
