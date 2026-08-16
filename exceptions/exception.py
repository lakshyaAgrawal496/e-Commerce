class AppError(Exception):
    pass


class NotFoundError(AppError):
    pass

class ProductNotFoundError(NotFoundError):
    pass

class OrderNotFoundError(NotFoundError):
    pass

class CartNotFoundError(NotFoundError):
    pass

class InventoryNotFoundError(NotFoundError):
    pass

class PaymentNotFoundError(NotFoundError):
    pass

class ReturnNotFoundError(NotFoundError):
    pass

class UserNotFoundError(NotFoundError):
    pass


class ValidationError(AppError):
    pass

class InvalidEmailError(ValidationError):
    pass

class ProductSearchError(ValidationError):
    pass


class BusinessRuleError(AppError):
    pass

class InsufficientStockError(BusinessRuleError):
    pass

class UserAlreadyExistsError(BusinessRuleError):
    pass

class NotOwnerError(BusinessRuleError):
    pass


class AuthError(AppError):
    pass

class InvalidCredentialsError(AuthError):
    pass