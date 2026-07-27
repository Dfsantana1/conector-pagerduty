# Conector PagerDuty (CON-080)

Gestión de incidentes y alertas on-call: crear, reconocer, resolver y consultar on-call.

> Scaffold Ruvic listo para integrar en OpenHands. Implementa la API real en `lib/ruvic_pagerduty_connector/client.py` antes de producción.

## Instalación

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ./lib
```

O desde Git (cuando publiques el repo):

```bash
pip install git+https://github.com/YOUR_ORG/conector-pagerduty.git#subdirectory=lib
```

## Variables de entorno (`RUVIC_PAGERDUTY_*`)

| Variable | Obligatoria | Descripción |
|----------|-------------|-------------|
| `RUVIC_PAGERDUTY_API_TOKEN` | Sí (secreto) | User/API token |
| `RUVIC_PAGERDUTY_FROM_EMAIL` | Sí | Email del usuario que actúa |
| `RUVIC_PAGERDUTY_API_BASE` | No | Default https://api.pagerduty.com |

Cómo obtenerlas: ver el documento raíz `ENV_VARS_CONECTORES.md` en la carpeta `conectores/`.

## Prueba local

```bash
# exporta las RUVIC_* necesarias, luego:
python test_connection.py
```

## Estructura

```
conector-pagerduty/
├── lib/                    # paquete pip (ruvic-pagerduty-connector)
├── manifest.json
├── SKILL.md                # name: pagerduty
├── test_connection.py
├── docs/assets/icon.svg
└── README.md
```

## Notas de integración OpenHands

1. Publica el repo y apunta `library.install` en `manifest.json`.
2. Añade la URL a `ruvic_config/connector-requirements.txt`.
3. Corre `./run-dev-local.sh --sync` (o `sync_upstream` + `sync_in_repo`).
4. Verifica en **Settings → Conectores**.
