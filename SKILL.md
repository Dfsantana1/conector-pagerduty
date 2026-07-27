---
name: pagerduty
description: >
  Usa la librería ruvic_pagerduty_connector para gestión de incidentes y alertas on-call: crear, reconocer, resolver y consultar on-call.
  Úsala cuando el usuario pida operaciones relacionadas con PagerDuty.
triggers:
- pagerduty
- incident
- on-call
- alerta
- itsm
---

# Conector PagerDuty (ruvic_pagerduty_connector)

Librería Python scaffold del conector **CON-080**. Está pensada para instalarse con:

```bash
pip install git+https://github.com/YOUR_ORG/conector-pagerduty.git#subdirectory=lib
```

## Regla crítica de credenciales

El código generado **NUNCA hardcodea credenciales**. Siempre lee variables de entorno `RUVIC_PAGERDUTY_*`:

| `RUVIC_PAGERDUTY_API_TOKEN` | Sí (secreto) | User/API token |
| `RUVIC_PAGERDUTY_FROM_EMAIL` | Sí | Email del usuario que actúa |
| `RUVIC_PAGERDUTY_API_BASE` | No | Default https://api.pagerduty.com |

Si estas variables NO existen, el conector no está configurado: no generes código que lo use; indica al usuario que lo configure en **Settings → Conectores**.

## Operaciones previstas

`incident.create`, `incident.acknowledge`, `incident.resolve`, `oncall.get`

## Ejemplo mínimo

```python
from ruvic_pagerduty_connector import Client

client = Client()  # lee env vars RUVIC_PAGERDUTY_*
print(client.ping())  # health / auth check
```

## Notas

- Scaffold inicial: implementa `client.py` contra la API real antes de producción.
- El `name` del frontmatter debe ser `pagerduty` (guiones), no el id `pagerduty`.
