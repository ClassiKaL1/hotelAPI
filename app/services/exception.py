class NotFoundError(Exception):
    """Exception raised when a requested resource is not found."""
    def __init__(self, message: str = "Resource not found"):
        self.message = message
        super().__init__(self.message)

class ValidationError(Exception):
    """Exception raised for validation errors."""
    def __init__(self, message: str = "Validation error"):
        self.message = message
        super().__init__(self.message)