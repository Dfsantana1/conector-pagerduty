# Conector PagerDuty (CON-080)

El conector PagerDuty permite crear, reconocer y resolver incidentes, y consultar escalaciones on-call.

## Instalación

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ./lib
```

Desde Git (ajusta la org):

```bash
pip install git+https://github.com/Dfsantana1/conector-pagerduty.git#subdirectory=lib
```

## Permisos / prerrequisitos

Ver `docs/index.html` sección 4. Resumen: El token debe poder:

## Variables de entorno

| Variable | Campo |
|----------|-------|
| `RUVIC_PAGERDUTY_API_TOKEN` | API Token |
| `RUVIC_PAGERDUTY_FROM_EMAIL` | From email |
| `RUVIC_PAGERDUTY_API_BASE` | API base |

## Prueba local

```bash
# exporta las RUVIC_PAGERDUTY_* necesarias
python test_connection.py
```

## Documentación portal

- Guía bilingüe: `docs/index.html` (abre en el navegador; estilos en `docs/assets/ruvic.css`)
- Icono catálogo: `docs/assets/icon.svg`
- Capturas: `docs/assets/img/` (reemplazar placeholders)

## Limitaciones conocidas

- `library.install` en `manifest.json` usa `Dfsantana1` hasta publicar el repo.
- Algunos endpoints Fortinet varían por versión de firmware; valida en tu release.
