class AIServiceError(Exception):
    """Base exception for AI service errors."""


class AIConnectionError(AIServiceError):
    """Raised when connection to AI service fails."""


class AITimeoutError(AIServiceError):
    """Raised when AI service takes too long to respond."""


class AIResponseError(AIServiceError):
    """Raised when AI service returns an invalid response."""