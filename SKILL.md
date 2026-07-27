---
name: pagerduty
description: >
  Usa la librería ruvic_pagerduty_connector para El conector PagerDuty permite crear, reconocer y resolver incidentes, y consultar escalaciones on-call.
  Úsala cuando el usuario pida operaciones relacionadas con PagerDuty.
triggers:
- pagerduty
- pagerduty
- incident
- incident
---

# Conector PagerDuty (ruvic_pagerduty_connector)

Librería Python para PagerDuty (CON-080). Está **preinstalada en el runtime** cuando el
conector está configurado (si no, instálala con
`pip install git+https://github.com/YOUR_ORG/conector-pagerduty.git#subdirectory=lib`).

## Regla crítica de credenciales

El código generado **NUNCA hardcodea credenciales**. Siempre se leen de variables de entorno:

| Variable | Contenido |
|----------|-----------|
| `RUVIC_PAGERDUTY_API_TOKEN` | API Token |
| `RUVIC_PAGERDUTY_FROM_EMAIL` | From email |
| `RUVIC_PAGERDUTY_API_BASE` | API base |

Si estas variables NO existen, el conector no está configurado: no generes código que lo use;
indica al usuario que lo configure en **Settings → Conectores**.

El código generado **NUNCA** usa nombres con segmento de alias (`_DEFAULT_`, `_TEST_`, etc.)
salvo que aparezcan en la sección autogenerada al final de este skill.

## Conexión (siempre igual)

```python
from ruvic_pagerduty_connector import Client

client = Client()  # lee RUVIC_PAGERDUTY_* del entorno automáticamente
print(client.ping())
```

## Capacidad 1 — Crear incidente

```python
from ruvic_pagerduty_connector import Client

client = Client()
inc = client.incident_create(
    title="API latencia alta",
    service_id="PXXXXXX",
    urgency="high",
    body="p95 > 2s durante 10m",
)
print(inc["incident"]["id"])
```

## Capacidad 2 — Reconocer / resolver

```python
client.incident_acknowledge("PXXXXXX")
client.incident_resolve("PXXXXXX")
```

## Capacidad 3 — On-call

```python
oncalls = client.oncall_get()
print(oncalls)
```

## Manejo de errores

```python
from ruvic_pagerduty_connector import AuthError, DataError, NetworkError

try:
    client.ping()
except AuthError:
    print("Credenciales inválidas — revisa la configuración del conector")
except NetworkError:
    print("No se pudo alcanzar el servicio — revisa host/red/firewall")
except DataError as e:
    print(f"Error de datos: {e}")
```

## Buenas prácticas al generar código

1. Lee credenciales SOLO vía el constructor de `Client` (env vars `RUVIC_PAGERDUTY_*`).
2. Nunca imprimas secretos (tokens, JSON de SA, client secrets) en logs ni en la salida.
3. Usa límites razonables en listados/búsquedas.
4. Menciona en el comando las variables `RUVIC_PAGERDUTY_*` si el sandbox las inyecta por mención.
\n
