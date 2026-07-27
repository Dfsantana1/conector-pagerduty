"""Prueba de conexión estándar del conector pagerduty.

Firma estándar Ruvic: def test_connection() -> tuple[bool, str]
- Lee la configuración EXCLUSIVAMENTE de las env vars RUVIC_PAGERDUTY_*.
- Nunca lanza excepciones; retorna (ok, mensaje).
"""

from __future__ import annotations


def test_connection() -> tuple[bool, str]:
    try:
        from ruvic_pagerduty_connector import AuthError, Client, DataError, NetworkError
    except ImportError:
        return (
            False,
            "La librería ruvic-pagerduty-connector no está instalada. "
            "Instala con: pip install -e ./lib",
        )

    try:
        client = Client()
    except ValueError as exc:
        return False, str(exc)

    try:
        msg = client.ping()
    except AuthError as exc:
        return False, f"Autenticación fallida: {exc}"
    except NetworkError as exc:
        return False, f"Error de red: {exc}"
    except DataError as exc:
        return False, f"Error de datos: {exc}"
    except Exception as exc:
        return False, f"Error inesperado: {exc}"

    return True, f"Conexión exitosa (PagerDuty): {msg}"


if __name__ == "__main__":
    ok, message = test_connection()
    print(f"{'OK' if ok else 'FALLO'}: {message}")
    raise SystemExit(0 if ok else 1)
\n
