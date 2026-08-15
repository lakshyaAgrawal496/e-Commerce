class ProductSearchError(ValueError):
    pass

class NotExistError(ValueError):
    pass

class InsufficientError(ValueError):
    pass

class EmailFormattingError(ValueError):
    pass

class UserAlreadyExistsError(ValueError):
    pass

class UserNotFoundError(ValueError):
    pass

class InvalidCredentialsError(ValueError):
    pass