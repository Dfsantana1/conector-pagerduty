"""Excepciones tipadas del conector."""


class ConnectorError(Exception):
    """Error base del conector."""


class AuthError(ConnectorError):
    """Fallo de autenticación / autorización."""


class NetworkError(ConnectorError):
    """Error de red / timeout / DNS."""


class DataError(ConnectorError):
    """Respuesta inesperada o datos inválidos."""
\n
