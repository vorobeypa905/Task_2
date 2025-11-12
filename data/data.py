class Data:
    # User data
    DEFAULT_PASSWORD = "Qwerty123"
    DEFAULT_NAME = "PVorobev"

    # Error messages
    ERROR_USER_EXISTS = "User already exists"
    ERROR_REQUIRED_FIELDS = "Email, password and name are required fields"
    ERROR_INCORRECT_CREDENTIALS = "email or password are incorrect"
    ERROR_UNAUTHORIZED = "You should be authorised"
    ERROR_INGREDIENTS_REQUIRED = "Ingredient ids must be provided"

    # Test ingredients (example hashes - should be replaced with actual ones)
    VALID_INGREDIENTS = [
        "61c0c5a71d1f82001bdaaa6d",  # bun
        "61c0c5a71d1f82001bdaaa6f",  # main
        "61c0c5a71d1f82001bdaaa71"  # sauce
    ]

    INVALID_INGREDIENTS = ["61c0c5a71d1f82001fffffff"]

    # Updated user data
    UPDATED_NAME = "Updated Test User"
    UPDATED_EMAIL_DOMAIN = "updated.test.ru"