# Value Betting System

Sistema de detección de value betting **escalable y multi-deporte**, diseñado para comparar cuotas de casas soft contra sharps e identificar oportunidades de arbitraje.

> **Arquitectura extensible:** Preparado para soportar múltiples deportes, mercados y bookmakers.  
> **Implementación inicial:** NBA (main markets) | Versus (soft) vs Pinnacle/Circa (sharps)

## Stack Tecnológico

- **Python 3.11+** con uvloop
- **PostgreSQL 16** para almacenamiento
- **Redis 7** para caché y deduplicación
- **Playwright** para scraping
- **Telegram** para alertas

## Estructura del Proyecto

```
src/
├── core/           # Lógica de negocio
├── infrastructure/ # Adaptadores externos (DB, Redis, APIs)
├── orchestration/  # Coordinación de flujos
└── observability/  # Métricas y health checks
```

## Setup Desarrollo

```bash
# Clonar e instalar dependencias
git clone <repo>
cd value_americanos
pip install -e .[dev]

# Levantar servicios
docker compose up -d

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus credenciales

# Ejecutar migraciones
python scripts/migrate.py

# Insertar datos iniciales
python scripts/seed.py

# Ejecutar la aplicación
python -m src.main
```

## Documentación

- [Roadmap de Desarrollo](docs/roadmap.md)
- [Esquema de Base de Datos](docs/database-schema.md)
- [Plan de Scraping](docs/scraping-plan.md)
- [Documentación API](docs/api-documentation.md)
- [Guía de Endpoints](docs/guia-endpoints-proyecto.md)
- [Límites y Polling](docs/limites-api-polling.md)
- [Estrategia Sharps](docs/reporte_estrategia_sharps.md)
- [Bookmakers Disponibles](docs/bookmakers-disponibles.md)

### Investigación Previa

Documentos de análisis y estudio previo que fundamentan las decisiones de diseño:

- [Estudio de Eficiencia de Mercados](docs/research/estudio-eficiencia-mercados.md) - Análisis técnico sobre mercados de apuestas y oráculos
- [Ranking Sharpness NFL](docs/research/ranking-sharpness-nfl.md) - Comparativa de bookmakers sharps para NFL
- [Análisis Comparativo de Sharps](docs/research/analisis-comparativo-sharps.md) - Informe técnico sobre Circa, Pinnacle, FanDuel y DraftKings
- [Pre-diseño Value Betting](docs/research/prediseno-value-betting.md) - Documento de diseño inicial del sistema

## Fórmula de Detección de Valor

```
Comparar: SHARP (lado A) vs SOFT (lado B contrario)
Ejemplo: Sharp Under @2.05 vs Soft Over @1.99

Arb% = (1 - 1/sharp - 1/soft) × 100
     = (1 - 1/2.05 - 1/1.99) × 100
     = (1 - 0.4878 - 0.5025) × 100
     = +0.97%

Si Arb% >= -1% → VALOR DETECTADO
```

## Licencia

Privado - Todos los derechos reservados
