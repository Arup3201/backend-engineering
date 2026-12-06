# Any message passed to AppError as `safe_message` 
# must already be safe for external consumption/user view
class AppError(Exception):
    def __init__(self, code, safe_message):
        super().__init__(code, safe_message)
        self.code = code
        self.safe_message = safe_message

    def __str__(self):
        return self.safe_message

class ValidationError(AppError):
    def __init__(self, safe_message):
        super().__init__("VALIDATION_ERROR", safe_message)

class ConflictError(AppError):
    def __init__(self, safe_message):
        super().__init__("CONFLICT_ERROR", safe_message)

class NotFoundError(AppError):
    def __init__(self, safe_message):
        super().__init__("NOT_FOUND_ERROR", safe_message)

# This should ideally stop application from running unlike
# AppError that will be handled during runtime
class ConfigurationError(Exception):
    def __init__(self, safe_message):
        super().__init__(safe_message)
        self.safe_message = safe_message
