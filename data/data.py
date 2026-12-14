class ErrorMessages:
    USER_ALREADY_EXISTS = "User already exists"                               #403 Forbldden
    REQUIRED_FIELDS_MISSING = "Email, password and name are required fields"  #403 Forbldden
    INCORRECT_CREDENTIALS = "email or password are incorrect"                 #401 Unauthorized
    NO_INGREDIENTS_PROVIDED = "Ingredient ids must be provided"               #400 Bad Request

class InvalidData:
    INVALID_HASH = "invalid_хэш_123"
